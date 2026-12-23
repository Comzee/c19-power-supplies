#!/usr/bin/env python3
"""Draws an .asc as a PNG without LTspice, close to how LTspice shows it. The symbol shapes are read from LTspice's own
.asy files (its lib/sym folder), which are not in this repository; the font is Tahoma or Wine's free version of it.

python3 render.py <drawing.asc> <LTspice lib/sym folder> <tahoma.ttf> <out.png>"""
import math
import pathlib
import sys
from PIL import Image, ImageDraw, ImageFont
from asc import FLIPPED, ROT

K, SS, MARGIN, GAP = 1.0625, 2, 40, 1.1     # pixels per sheet unit, oversampling of the lines, white border and extra
                                            # space after a letter in pixels
WIRE, BODY, NOTE, TEXT, FILL, LOGO = "#0000ff", "#00007f", "#0100c8", "#010000", "#feffc0", "#ac7234"
EM, PITCH = {1: 17, 2: 24.4, 3: 34, 4: 43}, {1: 20, 2: 28, 3: 40, 4: 50}        # text size -> font pixels, line pitch
FIELDS = {"0": "InstName", "3": "Value", "123": "Value2", "39": "SpiceLine", "40": "SpiceLine2"}

lines, dashes, fills, texts, dots, logos = [], [], [], [], [], []


def ellipse(box, a0=0.0, a1=2 * math.pi):
    x1, x2, y1, y2 = *sorted(box[::2]), *sorted(box[1::2])
    n = 48
    return [((x1 + x2) / 2 + (x2 - x1) / 2 * math.cos(a0 + (a1 - a0) * i / n),
             (y1 + y2) / 2 + (y2 - y1) / 2 * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def arc(v):
    """Counter-clockwise on the screen from the third point to the fourth, on the ellipse in the box of the first two."""
    cx, cy, rx, ry = (v[0] + v[2]) / 2, (v[1] + v[3]) / 2, abs(v[2] - v[0]) / 2, abs(v[3] - v[1]) / 2
    a0, a1 = (math.atan2((v[i + 1] - cy) / ry, (v[i] - cx) / rx) for i in (4, 6))
    return ellipse(v[:4], a0, a1 if a1 < a0 else a1 - 2 * math.pi)


def symbol(lib, name, ox, oy, rot, windows, attrs):
    at = lambda p: tuple(a + b for a, b in zip(ROT[rot](*p), (ox, oy)))
    asy = (lib / (name.replace("\\\\", "/").replace("\\", "/") + ".asy")).read_text(errors="replace").splitlines()
    chip = any(s.startswith("PINATTR PinName") for s in asy) and "RECTANGLE" in "".join(asy)
    pin, places = None, {}
    for s in asy:
        t = s.split()
        v = [int(c) for c in t[2:] if c.lstrip("-").isdigit()] if t and t[0] in ("LINE", "RECTANGLE", "CIRCLE", "ARC") else []
        if not t:
            continue
        if t[0] == "LINE":
            lines.append(([at(v[:2]), at(v[2:4])], BODY))
        elif t[0] == "RECTANGLE":
            fills.append((at(v[:2]), at(v[2:4])))
            c = [(v[0], v[1]), (v[2], v[1]), (v[2], v[3]), (v[0], v[3]), (v[0], v[1])]
            lines.append(([at(p) for p in c], BODY))
        elif t[0] == "CIRCLE":
            lines.append(([at(p) for p in ellipse(v)], BODY))
        elif t[0] == "ARC":
            lines.append(([at(p) for p in arc(v)], BODY))
        elif t[0] == "TEXT" and t[5:] == ["LT"]:
            logos.append(at((int(t[1]), int(t[2]))))
        elif t[0] == "WINDOW":
            places[t[1]] = t[2:]
        elif t[0] == "SYMATTR" and t[1] in ("Value",) and len(t) > 2:
            attrs.setdefault("Value", s.split(None, 2)[2])
        elif t[0] == "PIN":
            pin = at((int(t[1]), int(t[2]))), t[3], int(t[4])
        elif t[:2] == ["PINATTR", "PinName"] and pin[1] != "NONE" and chip:
            (x, y), side, off = pin
            dx, dy, just = {"LEFT": (off + 5, 0, "Left"), "RIGHT": (-off - 5, 0, "Right"),
                            "TOP": (0, off + 14, "Center"), "BOTTOM": (0, -off - 14, "Center")}[side]
            texts.append((x + dx, y + dy, just, 2, t[2], TEXT))
    for n, w in (places | windows).items():
        if attrs.get(FIELDS.get(n)):
            just = w[2].removeprefix("V")
            if rot in FLIPPED:
                just = {"Left": "Right", "Right": "Left"}.get(just, just)
            s = attrs[FIELDS[n]].replace("u", "µ") if attrs[FIELDS[n]][:1].isdigit() else attrs[FIELDS[n]]
            texts.append((*at((int(w[0]), int(w[1]))), just, int(w[3]), s, TEXT))


def read(text, lib):
    ends, flags, part = {}, [], None
    for s in text.splitlines() + ["END"]:
        t = s.split()
        if part and t[0] not in ("WINDOW", "SYMATTR"):
            symbol(lib, *part)
            part = None
        if t[0] == "WIRE":
            a, b = tuple(map(int, t[1:3])), tuple(map(int, t[3:5]))
            lines.append(([a, b], WIRE))
            ends.setdefault(a, []).append(b)
            ends.setdefault(b, []).append(a)
        elif t[0] == "FLAG":
            flags.append((int(t[1]), int(t[2]), t[3]))
        elif t[0] == "SYMBOL":
            part = (t[1], int(t[2]), int(t[3]), t[4], {}, {})
        elif t[0] == "WINDOW":
            part[4][t[1]] = t[2:]
        elif t[0] == "SYMATTR":
            part[5][t[1]] = s.split(None, 2)[2]
        elif t[0] == "TEXT":
            x, y, just, size, body = s.split(None, 5)[1:]
            for i, row in enumerate(body[1:].split("\\n")):
                texts.append((int(x), int(y) + i * PITCH[int(size)], just, int(size), row, NOTE if body[0] == ";" else TEXT))
        elif t[0] in ("LINE", "RECTANGLE"):
            x1, y1, x2, y2 = map(int, t[2:6])
            c = [(x1, y1), (x2, y2)] if t[0] == "LINE" else [(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)]
            dashes.extend(zip(c, c[1:]))
    dots.extend(p for p, e in ends.items() if len(e) > 2)
    for x, y, name in flags:
        side = {((p[0] > x) - (p[0] < x), (p[1] > y) - (p[1] < y)) for p in ends.get((x, y), [])}
        if name == "0":
            lines.append(([(x - 18, y), (x + 18, y), (x, y + 18), (x - 18, y)], WIRE))
        elif side == {(1, 0)}:
            texts.append((x - 2, y, "Right", 2, name, TEXT))
        elif side == {(-1, 0)}:
            texts.append((x + 2, y, "Left", 2, name, TEXT))
        else:
            texts.append((x, y + (16 if (0, -1) in side else -14), "Center", 2, name, TEXT))


def paint(font, out):
    face = {n: ImageFont.truetype(font, em) for n, em in EM.items()}
    spans = []
    for x, y, just, size, s, _ in texts:
        w = (face[size].getlength(s) + GAP * len(s)) / K
        x0 = {"Center": x - w / 2, "Right": x - w}.get(just, x)
        spans.append((x0, y - PITCH[size] / 2, x0 + w, y + PITCH[size] / 2))
    pts = [p for c, _ in lines for p in c] + [p for d in dashes for p in d] + [p for s in spans for p in (s[:2], s[2:])]
    x0, y0 = (min(p[i] for p in pts) for i in (0, 1))
    size = [round((max(p[i] for p in pts) - o) * K) + 2 * MARGIN for i, o in ((0, x0), (1, y0))]
    px = lambda p, k=SS: (((p[0] - x0) * K + MARGIN) * k, ((p[1] - y0) * K + MARGIN) * k)
    img = Image.new("RGB", [s * SS for s in size], "white")
    d = ImageDraw.Draw(img)
    for a, b in fills:
        (ax, ay), (bx, by) = px(a), px(b)
        d.rectangle((min(ax, bx), min(ay, by), max(ax, bx), max(ay, by)), FILL)
    for a, b in dashes:
        n = max(1, round(math.dist(a, b) * K / 5))
        for i in range(0, n, 2):
            q = [tuple(m + (c - m) * f / n for m, c in zip(a, b)) for f in (i, i + 1)]
            d.line([px(p) for p in q], NOTE, SS)
    for colour in (WIRE, BODY):
        for c, col in lines:
            if col == colour:
                q = [px(p) for p in c]
                d.line(q, col, 3 * SS, "curve")
                for x, y in q:          # round ends
                    d.ellipse((x - SS * 1.5, y - SS * 1.5, x + SS * 1.5 - 1, y + SS * 1.5 - 1), col)
    for p in dots:
        x, y = px(p)
        d.rectangle((x - 5 * SS, y - 5 * SS, x + 5 * SS, y + 5 * SS), WIRE)
    for p in logos:                     # a plain stand-in for the maker's logo: a slanted LT
        x, y = px(p)
        slant = lambda *q: [(x + (a - b * 0.45) * SS, y + b * SS) for a, b in q]
        d.polygon(slant((-24, -16), (-15, -16), (-15, 9), (-2, 9), (-2, 17), (-24, 17)), LOGO)
        d.polygon(slant((-9, -16), (24, -16), (24, -8), (12, -8), (12, 17), (3, 17), (3, -8), (-9, -8)), LOGO)
    img = img.resize(size, Image.BOX)
    d = ImageDraw.Draw(img)
    for (_, _, _, n, s, colour), box in zip(texts, spans):
        x, y = px((box[0], (box[1] + box[3]) / 2), 1)
        for i, c in enumerate(s):
            d.text((x + face[n].getlength(s[:i]) + GAP * i, y + EM[n] * 0.36), c, colour, face[n], "ls")
    img.quantize(128, Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(out, optimize=True)
    print(f"wrote {pathlib.Path(out).name} {size[0]} x {size[1]}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    read(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"), pathlib.Path(sys.argv[2]))
    paint(sys.argv[3], sys.argv[4])
