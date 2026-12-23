"""B03 sesleri: sinsi, parmak ucunda pizzicato; kuşta ıslık."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402
from miks import Miks, akordeon, boing, can, gum, hisir, islik, kagit, kayan, tel, tik  # noqa: E402,F401

m = Miks(B)
m.muzik(126, dict(duvar=("Am", "Dm"), sarilma=("Dm", "Am"), park=("F", "G", "C"), kus=("F", "C"), oyun=("C", "F", "G", "C"), kacis=("Am", "G")),
        (69, None, 72, 71, 69, None, 76, None, 74, 72, None, 71, 72, None, 67, None), islik, 2, g=.10)
s = by("s01")
for k in range(4):
    m.e(tik(420), "duvar", .05 + k * .16, .25)
m.e(kayan(500, 1300, .5), "duvar", s + .40, .22)
for k in range(6):
    m.e(tik(700 + 60 * k), "duvar", s + .45 + k * .09, .25)
m.e(hisir(.32), "sarilma", 0, .35)
m.e(boing(200, 300, .3), "sarilma", .35, .25)
m.e(kayan(1000, 350, .5), "park", .03, .28)
X = by("a2") - .20
for t in (.62, .72, .80, X - .10, X):
    m.e(kagit(), "park", t, .8)
for k in range(round((X - .8) / .5)):
    m.e(boing(200, 460, .3), "park", .80 + k * .5, .35)
m.e(hisir(.9, 500, 4000), "park", X + .05, .55)
m.e(kayan(400, 1100, .8), "park", X + .05, .12)
for k in range(5):
    m.e(hisir(.10, 600, 3000), "kus", .08 + k * .17, .5)
m.e(tel(84), "kus", .92, .35)
for k, n in enumerate((88, 91, 88)):
    m.e(islik(n, .12), "kus", 1.02 + k * .10, .14)
for k in range(4):
    m.e(kagit(.12), "oyun", k * .5, .5)
    m.e(can((72, 76, 79, 84)[k]), "oyun", k * .5, .22)
m.e(boing(250, 600, .4), "oyun", 1.72, .3)
m.e(gum(.35, 85), "oyun", 2.12, .7)
s = by("s06")
m.e(kayan(700, 420, .25), "kacis", .28, .25)
m.e(kayan(500, 1300, .5), "kacis", s + .18, .22)
for k in range(6):
    m.e(tik(700 + 60 * k), "kacis", s + .22 + k * .09, .25)
m.bitir()
