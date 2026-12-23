"""Draws an LTspice netlist as an LTspice schematic. Used by <design>/layout.py.

Values, models and directives come from the netlist; a layout holds only where each part sits, how the wires run and
what the notes say. The drawing is then read back by geometry: every pin must land on the net the netlist gives it,
no part may overlap another or have a wire through it, no wire may end in the air, no text may overlap. Any failure
exits 1 and writes nothing. check_asc.py compares LTspice's own netlist of the .asc with the source netlist."""
import pathlib
import re
import sys

# Symbol pins in SpiceOrder and body box (x1, y1, x2, y2), copied from LTspice 26.2.1 lib/sym/*.asy
SYMS = {
    "res": ([(16, 16), (16, 96)], (0, 16, 32, 96)),
    "ind": ([(16, 16), (16, 96)], (0, 16, 32, 96)),
    "cap": ([(16, 0), (16, 64)], (0, 0, 32, 64)),
    "polcap": ([(16, 0), (16, 64)], (0, 0, 32, 64)),
    "diode": ([(16, 0), (16, 64)], (0, 0, 32, 64)),
    "schottky": ([(16, 0), (16, 64)], (0, 0, 32, 64)),
    "voltage": ([(0, 16), (0, 96)], (-32, 16, 32, 96)),
    "bv": ([(0, 16), (0, 96)], (-32, 16, 32, 96)),
    "bi": ([(0, 0), (0, 80)], (-32, 0, 32, 80)),        # arrow from pin 1 to pin 2, the SPICE direction
    "sw": ([(0, 16), (0, 96), (-48, 80), (-48, 32)], (-48, 16, 32, 96)),
    "pnp": ([(64, 0), (0, 48), (64, 96)], (0, 0, 64, 96)),      # C B E
    "pmos": ([(48, 0), (0, 80), (48, 96)], (0, 0, 48, 96)),     # D G S; LTspice ties the body to S
    r"Misc\\SCR": ([(16, 0), (-32, 64), (16, 64)], (-32, 0, 32, 64)),                   # A G K
    r"References\\TLV431": ([(0, -48), (0, 48), (-48, 0)], (-48, -48, 48, 48)),         # K A R
    r"PowerProducts\\LT3081": ([(128, 48), (0, 112), (-128, 48), (128, -48), (-128, -48), (0, -112)],
                               (-128, -112, 128, 112)),
    r"PowerProducts\\LT3045": ([(-240, -144), (-240, 0), (-240, 112), (96, 160), (224, 160), (-128, 160), (0, 160),
                                (304, 80), (304, 0)], (-240, -192, 304, 160)),  # IN EN PG ILIM PGFB SET GND OUTS OUT
}
# Chips keep their labels inside the body, where the symbol has them: centre of the name, centre of the value.
CHIPS = {r"PowerProducts\\LT3081": ((0, -48), (0, 48)), r"PowerProducts\\LT3045": ((202, -143), (202, -79))}
# Model pins the symbol does not have, by model: LTspice gives each a net of its own, connected to nothing.
HIDDEN = {"LT3045": 1}
# Symbols that bring their own subcircuit: how to make the instance call the netlist's one instead.
OVERRIDE = {r"References\\TLV431": ['SYMATTR SpiceModel ""', "SYMATTR Value2 {value}"]}
ROT = {        # rotate, then mirror left-right; confirmed against LTspice's own netlist of a drawing
    "R0": lambda x, y: (x, y), "R90": lambda x, y: (-y, x), "R180": lambda x, y: (-x, -y), "R270": lambda x, y: (y, -x),
    "M0": lambda x, y: (-x, y), "M90": lambda x, y: (y, x), "M180": lambda x, y: (x, -y), "M270": lambda x, y: (-y, -x),
}
INVERSE = {r: r for r in ROT} | {"R90": "R270", "R270": "R90"}
SIDEWAYS = ("R90", "R270", "M90", "M270")       # text needs the V... justifications to read level
FLIPPED = ("R180", "M0", "R270", "M90")         # LTspice swaps left and right justification here
CHAR, LINE = {1: 9, 2: 13.5, 3: 19, 4: 24}, {1: 20, 2: 30, 3: 40, 4: 50}    # text size -> width of a character, line pitch
# LTspice adds its standard.bjt to every schematic with a transistor and refuses a model that is defined twice, so a
# fitted model with a name from that library is renamed on the sheet. Nothing else differs from the source netlist.
RENAMED = {"2N3906": "2N3906_FIT"}
WRAP = 88               # directives longer than this continue on a "+" line


# --- netlist -------------------------------------------------------------------------------------------------
def parse(text):
    """(elements {ref: (nodes, rest)}, directives [str]); a .subckt block is one directive of several lines"""
    text = re.sub(r"\r?\n\+", " ", text)
    parts, directives, block = {}, [], None
    for line in text.splitlines():
        line = line.strip()
        if block is not None:
            block.append(line)
            if line.lower().startswith(".ends"):
                directives.append("\n".join(block))
                block = None
            continue
        if not line or line.startswith("*") or line.lower() in (".end", ".backanno"):
            continue
        if line.lower().startswith(".subckt"):
            block = [line]
            continue
        if line.startswith(".") or re.match(r"K\w* L\w+ L\w+ [\d.]+$", line):    # coupled inductors are text on a sheet
            directives.append(line)
            continue
        t = line.split()
        n = {"X": len(t) - 2, "S": 4, "M": 4, "Q": 3}.get(t[0][0].upper(), 2)
        if t[0] in parts:
            sys.exit(f"{t[0]} is in the netlist twice")
        parts[t[0]] = (t[1:1 + n], " ".join(t[1 + n:]))
    return parts, directives


def unused_pins(parts):
    """Gives the unconnected net of every hidden model pin the same name, after checking that nothing else is on it."""
    used = [n for nodes, _ in parts.values() for n in nodes]
    for ref, (nodes, rest) in parts.items():
        if rest in HIDDEN and len(nodes) > HIDDEN[rest] and used.count(nodes[HIDDEN[rest]]) == 1:
            nodes[HIDDEN[rest]] = "(unused)"


def rename(parts, directives):
    for ref, (nodes, rest) in parts.items():
        if ref[0] == "Q" and rest in RENAMED:
            parts[ref] = nodes, RENAMED[rest]
    models = {f".model {a} ": f".model {b} " for a, b in RENAMED.items()}
    for i, d in enumerate(directives):
        for a, b in models.items():
            if d.startswith(a):
                directives[i] = b + d[len(a):]


def wrap(directive):
    if "\n" in directive or len(directive) <= WRAP:
        return directive
    out, line = [], ""
    for word in directive.split(" "):
        if line and len(line) + len(word) + 1 > WRAP:
            out.append(line)
            line = "+"
        line = f"{line} {word}" if line else word
    return "\n".join(out + [line])


def value_lines(ref, rest):
    """The value as up to four attributes, which LTspice joins again with spaces."""
    if ref[0] == "C":
        return rest.split()
    if ref[0] == "B" and len(rest) > 36:
        size = max(26, len(rest) // 4 + 8)
        out, line = [], ""
        for piece in re.findall(r"[^,]*,|[^,]+$", rest):
            if line and len(line) + len(piece) > size:
                out.append(line)
                line = ""
            line += piece
        return out + [line]
    return [rest]


# --- drawing -------------------------------------------------------------------------------------------------
class Sheet:
    def __init__(self, layout, source):
        self.v = layout
        self.parts, self.directives = parse(source)
        rename(self.parts, self.directives)
        self.spots = layout["PARTS"]
        self.labels = layout["LABELS"]
        if missing := set(self.parts) - set(self.spots):
            sys.exit(f"no place on the sheet for {sorted(missing)}")
        self.placed = {r: self.place(r) for r in self.spots}
        self.segs = self.segments()
        self.texts = []         # (what, box) for the overlap check
        self.asc_text = []

    def place(self, ref):
        sym, px, py, rot = self.spots[ref][:4]
        pins, box = SYMS[sym]
        dx, dy = ROT[rot](*pins[0])
        ox, oy = px - dx, py - dy
        at = lambda p: tuple(a + b for a, b in zip(ROT[rot](*p), (ox, oy)))
        a, b = at(box[:2]), at(box[2:])
        return ox, oy, [at(p) for p in pins], (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))

    def segments(self):
        """The wires cut at every pin, label, corner and tee, as LTspice stores them."""
        raw = [(a, b) for line in self.v["WIRES"] for a, b in zip(line, line[1:])]
        marks = {p for s in raw for p in s} | {p for v in self.placed.values() for p in v[2]}
        marks |= {(x, y) for x, y, _ in self.labels}
        out = []
        for a, b in raw:
            if a[0] != b[0] and a[1] != b[1]:
                sys.exit(f"wire {a}-{b} is not orthogonal")
            on = sorted(p for p in marks if min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
                        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))
            out += zip(on, on[1:])
        return out

    def text(self, x, y, size, body, kind=";"):
        self.asc_text.append(f"TEXT {x} {y} Left {size} {kind}" + body.replace("\n", "\\n"))
        self.texts.append((body.split("\n")[0][:30], text_box(x, y, "Left", size, body)))

    def part(self, ref):
        """SYMBOL lines of one part. Labels go right (upright part) or above and below (lying part) unless the layout
        says "left", "right", "above" or "below"."""
        sym, _, _, rot, *side = self.spots[ref]
        ox, oy, _, box = self.placed[ref]
        rest = self.parts[ref][1]
        values = value_lines(ref, rest)
        out = [f"SYMBOL {sym} {ox} {oy} {rot}"]
        if sym in CHIPS:
            if not sym.endswith("\\" + rest):
                sys.exit(f"{ref} is drawn as {sym} but the netlist says {rest}")
            for s, (dx, dy) in zip((ref, rest), CHIPS[sym]):
                self.texts.append((s, text_box(ox + dx, oy + dy, "Center", 2, s)))
            return out + [f"SYMATTR InstName {ref}"]
        if len(values) > 4:
            sys.exit(f"{ref} has more value fields than LTspice can show")
        shown = [ref] + values
        side = side[0] if side else "split" if rot in SIDEWAYS and sym != "sw" else "right"
        n, (x1, y1, x2, y2) = len(shown), box
        mid, gap = (x1 + x2) // 2, 20
        if side in ("left", "right"):
            x, just = (x2 + 6, "Left") if side == "right" else (x1 - 6, "Right")
            top = (y1 + y2) // 2 - (n - 1) * LINE[2] // 2
            spots = [(x, top + i * LINE[2], just) for i in range(n)]
        elif side == "above":
            spots = [(mid, y1 - gap - (n - 1 - i) * LINE[2], "Center") for i in range(n)]
        elif side == "below":
            spots = [(mid, y2 + gap + i * LINE[2], "Center") for i in range(n)]
        else:
            spots = [(mid, y1 - gap, "Center")] + [(mid, y2 + gap + i * LINE[2], "Center") for i in range(n - 1)]
        for win, s, (x, y, just) in zip((0, 3, 123, 39, 40), shown, spots):
            self.texts.append((s, text_box(x, y, just, 2, s)))
            if rot in FLIPPED:
                just = {"Left": "Right", "Right": "Left"}.get(just, just)
            lx, ly = ROT[INVERSE[rot]](x - ox, y - oy)
            out.append(f"WINDOW {win} {lx} {ly} {'V' if rot in SIDEWAYS else ''}{just} 2")
        out.append(f"SYMATTR InstName {ref}")
        out += [line.format(value=rest) for line in OVERRIDE.get(sym, [])]
        return out + [f"SYMATTR {a} {s}" for a, s in zip(("Value", "Value2", "SpiceLine", "SpiceLine2"), values)]

    def draw(self):
        v, asc = self.v, []
        symbols = [line for ref in self.parts for line in self.part(ref)]
        for x, title in v["TITLES"]:
            self.text(x, v["TITLE_Y"], 3, title)
        for x, note in v["NOTES"]:
            self.text(x, v["NOTE_Y"], 2, note)
        for t in v.get("TEXTS", []):
            self.text(*t)

        run = {k: x for d in self.directives if d.lower().startswith(".param") for k, x in re.findall(r"(\w+)=(\S+)", d)}
        tran = next(d for d in self.directives if d.lower().startswith(".tran")).split()
        y = v["DIR_Y"]
        self.text(-96, y, 4, v["INTRO"][0])
        self.text(-96, y + 64, 2, v["INTRO"][1].format(**run, seconds=float(tran[2]), minutes=f"{float(tran[2]) / 60:g}"))
        at = v.get("DIR_AT", {})        # groups that do not go into the row at DIR_Y
        groups = [("Parameters and run", (".param", ".tran", ".options", ".ic", ".save")),
                  ("Models", (".model", ".lib", ".subckt", "k")), ("Measurements", (".meas",))]
        known = tuple(k for _, g in groups for k in g)
        if odd := [d for d in self.directives if not d.lower().startswith(known)]:
            sys.exit(f"no place on the sheet for {odd}")
        x = -96 + v.get("INTRO_WIDTH", 1264)
        for name, keys in groups:
            body = "\n".join(wrap(d) for d in self.directives if d.lower().startswith(keys))
            gx, gy = at.get(name, (x, y))
            self.text(gx, gy, 3, name)
            self.text(gx, gy + 64, 2, body, "!")
            x += name not in at and (int(max(map(len, body.split("\n"))) * CHAR[2]) + 128) // 16 * 16

        size = [max(b[i] for _, b in self.texts) + 100 for i in (2, 3)]
        asc = ["Version 4.1", "SHEET 1 {} {}".format(*(int(s) // 16 * 16 for s in size))]
        asc += [f"WIRE {a[0]} {a[1]} {b[0]} {b[1]}" for a, b in self.segs]
        asc += [f"FLAG {x} {y} {n}" for x, y, n in self.labels]
        asc += symbols + self.asc_text
        asc += [f"LINE Normal {x2} {y2} {x1} {y1} 1" for x1, y1, x2, y2 in v.get("LINKS", [])]
        asc += [f"RECTANGLE Normal {x2} {y2} {x1} {y1} 2" for x1, y1, x2, y2 in v.get("BOXES", [])]
        return "\n".join(asc) + "\n"

    # --- checks ----------------------------------------------------------------------------------------------
    def label_box(self, x, y, name):
        """Where LTspice writes a net name: beyond the end of a wire, else over it (under it at a lower corner)."""
        w, h = len(name) * CHAR[2], 26
        ends = [b if a == (x, y) else a for a, b in self.segs if (x, y) in (a, b)]
        dirs = {((p[0] > x) - (p[0] < x), (p[1] > y) - (p[1] < y)) for p in ends}
        if dirs == {(1, 0)}:
            return (x - w - 4, y - h / 2, x - 2, y + h / 2)
        if dirs == {(-1, 0)}:
            return (x + 2, y - h / 2, x + w + 4, y + h / 2)
        if not dirs & {(1, 0), (-1, 0)}:
            return None         # written sideways: not allowed
        return (x - w / 2, y - h - 4, x + w / 2, y - 3) if (0, -1) not in dirs else (x - w / 2, y + 3, x + w / 2, y + h + 4)

    def check(self):
        names = ("every part of the netlist is drawn, on the netlist's nets", "no two parts overlap",
                 "every wire end is on a pin, a corner or tee, or a label",
                 "no wire touches a part except at that part's own pins", "no wire runs along another",
                 "parts, wires and labels are on the grid", "no text overlaps a text, a part or a wire")
        faults = {k: [] for k in names}
        net, apart, ends, through, along, grid, text = faults.values()
        parts, placed, segs = self.parts, self.placed, self.segs
        net += [f"{r} is not in both" for r in set(parts) ^ set(placed)]

        group = {}                              # union-find over wire ends, pins and labels
        def find(p):
            while group.setdefault(p, p) != p:
                p = group[p]
            return p
        for a, b in segs:
            group[find(a)] = find(b)
        for x, y, n in self.labels:
            group[find((x, y))] = find(n)
        nets = {}
        for r in parts:
            nodes = parts[r][0]
            nodes = nodes[:3] if r[0] == "M" and nodes[2] == nodes[3] else nodes
            if parts[r][1] in HIDDEN:
                nodes = [n for i, n in enumerate(nodes) if i != HIDDEN[parts[r][1]]]
            if len(nodes) != len(placed[r][2]):
                net.append(f"{r}: {len(nodes)} nodes, {len(placed[r][2])} pins")
            for i, (n, p) in enumerate(zip(nodes, placed[r][2])):
                if find(p) != find(n):
                    net.append(f"{r} pin {i + 1} at {p} is not on {n}")
                nets.setdefault(find(p), set()).add(n)
        net += [f"nets joined: {sorted(v)}" for v in nets.values() if len(v) > 1]
        net += [f"net {n} has no label" for v in nets.values() for n in v if n not in {f[2] for f in self.labels}]

        refs = list(placed)
        apart += [f"{a} and {b}" for i, a in enumerate(refs) for b in refs[i + 1:] if overlap(placed[a][3], placed[b][3])]

        marks = {p for v in placed.values() for p in v[2]} | {(x, y) for x, y, _ in self.labels}
        count = {}
        for s in segs:
            for p in s:
                count[p] = count.get(p, 0) + 1
        ends += [f"{p}" for p, c in count.items() if c < 2 and p not in marks]
        ends += [f"label {n} at {(x, y)} is on no wire" for x, y, n in self.labels if (x, y) not in count]

        for a, b in segs:
            for r, (_, _, own, box) in placed.items():
                i = (max(min(a[0], b[0]), box[0]), max(min(a[1], b[1]), box[1]),
                     min(max(a[0], b[0]), box[2]), min(max(a[1], b[1]), box[3]))
                if i[0] <= i[2] and i[1] <= i[3] and not (i[:2] == i[2:] and i[:2] in own):
                    through.append(f"{a}-{b} and {r}")
        along += [f"{s}" for s in set(segs) if segs.count(s) > 1]
        grid += [f"{r}" for r, v in placed.items() if v[0] % 16 or v[1] % 16]
        grid += [f"wire {a}-{b}" for line in self.v["WIRES"] for a, b in zip(line, line[1:]) if any(c % 16 for c in a + b)]
        grid += [f"label {n} {x} {y}" for x, y, n in self.labels if x % 8 or y % 16]

        boxes = list(self.texts)
        for x, y, n in self.labels:
            if n == "0":
                boxes.append(("ground symbol", (x - 16, y + 2, x + 16, y + 18)))
            elif box := self.label_box(x, y, n):
                boxes.append((f"label {n}", box))
            else:
                text.append(f"label {n} at {(x, y)} is on an upright wire, LTspice writes it sideways")
        wires = [((min(a[0], b[0]) - 1, min(a[1], b[1]) - 1, max(a[0], b[0]) + 1, max(a[1], b[1]) + 1), (a, b)) for a, b in segs]
        for i, (a, ba) in enumerate(boxes):
            text += [f"'{a}' and '{b}'" for b, bb in boxes[i + 1:] if overlap(ba, bb)]
            text += [f"'{a}' and {r}" for r, v in placed.items() if overlap(ba, v[3]) and self.spots[r][0] not in CHIPS]
            text += [f"'{a}' and wire {s}" for bw, s in wires if overlap(ba, bw)]
        for k, v in faults.items():
            print(f"{'FAIL' if v else 'PASS'}  {k}" + "".join(f"\n      {f}" for f in v))
        print(f"      {len(placed)} parts, {len(segs)} wire segments, {len(self.labels)} labels, {len(self.texts)} texts")
        return not any(faults.values())


def text_box(x, y, just, size, text):
    lines = text.split("\n")
    w, h = max(map(len, lines)) * CHAR[size], LINE[size] * 0.85
    x0 = {"Center": x - w / 2, "Right": x - w}.get(just, x)
    return (x0, y - h / 2, x0 + w, y + h / 2 + LINE[size] * (len(lines) - 1))


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


# --- blocks drawn the same way in more than one design (their circuits are in blocks.py) ---------------------
def fuse(ref, x, y):
    """A fuse that can open, lying on a rail at height y from x to x + 240: R{ref}, then S{ref}. (parts, wires, labels, box)"""
    return ({f"R{ref}": ("res", x, y, "R270"), f"S{ref}": ("sw", x + 160, y, "R270", "above")},
            [[(x + 80, y), (x + 160, y)], [(x + 176, y + 48), (x + 176, y + 80), (x + 144, y + 80)],
             [(x + 224, y + 48), (x + 224, y + 80)]],
            [(x + 120, y, f"{ref}m"), (x + 144, y + 80, f"{ref}h"), (x + 224, y + 80, "0")],
            (x - 32, y - 96, x + 272, y + 128))


def fuse_heat(ref, x, y):
    """The melting counter of that fuse, 608 wide, top node at height y. (parts, wires, labels)"""
    return ({f"B{ref}h": ("bi", x, y + 128, "R180"), f"C{ref}h": ("cap", x + 608, y + 32, "R0")},
            [[(x, y + 48), (x, y), (x + 608, y), (x + 608, y + 32)], [(x, y + 128), (x, y + 144)],
             [(x + 608, y + 96), (x + 608, y + 144)]],
            [(x + 304, y, f"{ref}h"), (x, y + 144, "0"), (x + 608, y + 144, "0")])


def crowbar(x, sense, short, bot):
    """The crowbar, from x to x + 760: it watches the rail at height sense and shorts the one at height short, the upper of
    the two, to 0. (parts, wires, labels)"""
    a, b, c, d = x, x + 272, x + 464, x + 672
    y = sense - 112
    return ({"Rt1": ("res", a, y + 176, "R0"), "Rt2": ("res", a, y + 480, "R0"), "Ct": ("cap", a + 112, y + 480, "R0"),
             "Reb": ("res", b, y + 144, "R0"), "Rbk": ("res", b, y + 256, "R0"),
             "XU2": (r"References\\TLV431", b, y + 368, "R0"), "Q2": ("pnp", c, y + 288, "M180"),
             "Rg": ("res", c, y + 336, "R0"), "Rgk": ("res", c, y + 512, "R0"),
             "Vscr": ("voltage", d, y + 208, "R0"), "XSCR1": (r"Misc\\SCR", d, y + 400, "R0")},
            [[(a, sense), (a, y + 176)], [(a, y + 256), (a, y + 480)], [(a, y + 560), (a, bot)],
             [(a, y + 416), (b - 48, y + 416)], [(a + 112, y + 416), (a + 112, y + 480)], [(a + 112, y + 544), (a + 112, bot)],
             [(b, short), (b, y + 144)], [(b, y + 224), (b, y + 256)], [(b, y + 240), (c - 64, y + 240)],
             [(b, y + 336), (b, y + 368)], [(b, y + 352), (b - 32, y + 352)], [(b, y + 464), (b, bot)],
             [(c, short), (c, y + 192)], [(c, y + 288), (c, y + 336)], [(c, y + 320), (c - 32, y + 320)],
             [(c, y + 416), (c, y + 512)], [(c, y + 464), (d - 48, y + 464)], [(c, y + 592), (c, bot)],
             [(d, short), (d, y + 208)], [(d, y + 288), (d, y + 400)], [(d, y + 336), (d + 32, y + 336)],
             [(d, y + 464), (d, bot)]],
            [(a + 56, y + 416, "ref"), (b - 32, y + 352, "k"), (b + 72, y + 240, "qb"), (c - 32, y + 320, "qc"),
             (c + 72, y + 464, "g"), (d + 32, y + 336, "scra")])


def merge(parts, wires, labels, *blocks):
    """Adds shared blocks to a layout's own parts, wires and labels."""
    for p, w, n, *_ in blocks:
        parts.update(p)
        wires += w
        labels += n


def main(layout):
    here = pathlib.Path(layout["__file__"]).resolve().parent
    src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here / layout["NETLIST"]
    dst = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else here / layout["SCHEMATIC"]
    sheet = Sheet(layout, src.read_text())
    asc = sheet.draw()
    if not sheet.check():
        sys.exit(1)
    dst.write_text(asc, newline="\r\n")
    print(f"wrote {dst.name}")
