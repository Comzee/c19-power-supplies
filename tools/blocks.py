"""Circuit blocks shared by the netlist generators (1-linear/gen.py, 2-battery/gen.py), and the writer."""
import pathlib, sys

# Crowbar: TL431 watches the regulator's OUTPUT {n}; the SCR shorts its INPUT {s}, after the fuse or adapter. A healthy
# regulator limits its own current, so an SCR on the output would never blow the fuse, only cook the regulator.
CROWBAR = """* --- crowbar: watches {n}, trips above 2.495*(1+{rtop}/{rbot}) V, shorts the regulator's input {s}
Rt1 {n} ref {rtop}
Rt2 ref 0 {rbot}
Ct ref 0 10n
XU2 k 0 ref TL431B
Rbk qb k 680
Reb {s} qb 1k
Q2 qc qb {s} 2N3906
Rg qc g 100
Rgk g 0 1k
Vscr {s} scra 0
XSCR1 scra g 0 SCR25"""

# A fuse that opens: heat above twice the rated current is summed and the link opens at the melting I2t.
FUSE = """* --- {ref}: fuse, {rcold} ohm cold, opens at {i2t} A2s (counted above {imin} A), then stays open
R{ref} {a} {ref}m {rcold}
S{ref} {ref}m {b} 0 {ref}h SWFUSE
B{ref}h 0 {ref}h I=max(I(R{ref})**2-{imin}**2,0)/{i2t}+if(V({ref}h)<3,limit(2k*(V({ref}h)-0.95),0,2k),0)
C{ref}h {ref}h 0 1 Rpar=1G"""

MODELS = """* --- models: fitted to datasheet figures, not vendor models
.model MBR1045 D(Is=1e-5 N=1.3 Rs=0.012 Cjo=600p M=0.5 BV=45 Ibv=1m)
.model 2N3906 PNP(Is=1e-14 Bf=200 Vaf=100 Ikf=0.1 Rb=10 Rc=0.8 Cjc=4.5p Cje=10p Tf=0.3n Tr=60n)
.model SWFUSE SW(Ron=0.1m Roff=10Meg Vt=-1 Vh=-20m)
.subckt TL431B K A R
Gk K A value={{limit(2*(V(R,A)-2.495),0,0.1)*limit(V(K,A)-1.8,0,1)}}
Rk K A 100k
Rr R A 1Meg
.ends
.subckt SCR25 A G K
* two-transistor thyristor: fires near 10 mA of gate current, about 1.2 V at 20 A
Q1 n G k1 NQ
Q2 G n a1 PQ
Ra A a1 5m
Rk k1 K 5m
Rgk G k1 100
.model NQ NPN(Is=1e-13 Bf=50 Ikf=500 Tf=0.5u)
.model PQ PNP(Is=1e-13 Bf=5 Ikf=500 Tf=0.5u)
.ends
.lib LT3081.sub"""
MODELS = MODELS.replace("{{", "{").replace("}}", "}")

def fuse(ref, a, b, rcold, i2t, imin):
    return FUSE.format(ref=ref, a=a, b=b, rcold=rcold, i2t=i2t, imin=imin)

def write(runs, here):
    out = pathlib.Path(here) / "netlists"
    out.mkdir(exist_ok=True)
    for old in out.glob("*.net"):
        old.unlink()
    for n, t in runs.items():
        (out / f"{n}.net").write_text(t, newline="\r\n")
    print(" ".join(runs))
