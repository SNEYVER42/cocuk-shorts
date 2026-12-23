"""B04 sesleri: neşeli akordeon polkası; yuvarlanırken hızlanan tıkırtı."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402
from miks import Miks, akordeon, boing, can, gum, hisir, islik, kagit, kayan, tel, tik  # noqa: E402,F401

m = Miks(B)
m.muzik(138, dict(yuru=("G", "D", "G"), don=("Em", "D"), ruzgar=("Em", "Am"), yuvar=("Am", "D"), meydan=("G", "D", "C", "G"), dagit=("C", "D", "G"), dongu=("G", "D")),
        (79, 79, 74, None, 76, 78, 79, None, 83, 81, 79, 78, 76, None, 74, None), akordeon, 2, g=.055)
for t in (.52, 1.08, 1.64):  # her yapışma
    m.e(kagit(.10), "yuru", t, .8)
    m.e(boing(300, 700, .22), "yuru", t, .35)
m.e(can(88), "yuru", .05, .14)
m.e(hisir(.32), "don", 0, .35)
e = B.son("s02")
m.e(hisir(.7, 500, 5000), "don", e, .7)
m.e(kayan(500, 900, .35), "don", e, .14)
m.e(kayan(900, 500, .35), "don", e + .35, .14)
for k in range(9):
    m.e(hisir(1.1, 250, 1800 + 300 * (k % 4)), "ruzgar", k * .6, .55)
for k in range(6):
    m.e(boing(300 + 50 * k, 700 + 50 * k, .2), "ruzgar", by("a2") + .15 + k * (B.sahneler[2][2] - B.sahneler[2][1] - by("a2") - .5) / 6, .28)
for k in range(24):
    m.e(gum(.16, 90 + 20 * (k % 3)), "yuvar", k * .125, .28)
m.e(kayan(900, 260, 2.6), "yuvar", .1, .10)
P = B.sahneler[4][1] + .42
m.sus(P - .15, P + .35)
m.e(gum(.7, 70), "meydan", .42, 1.3)
m.e(hisir(.6, 250, 3000), "meydan", .42, .9)
for t, n in ((.6, 6), (.8, 6)):
    for k in range(n):
        m.e(tik(380), "meydan", t + k * .07, .16)
for k in range(9):
    m.e(kagit(.10), "dagit", .05 + k * .06, .5)
    m.e(can((67, 71, 74, 79, 83, 79, 83, 86, 91)[k]), "dagit", .10 + k * .07, .13)
for k in range(14):  # alkış
    m.e(hisir(.05, 900, 5000), "dagit", .75 + k * .083, .5)
m.e(boing(300, 700, .22), "dongu", .85, .4)
m.e(kagit(.10), "dongu", .85, .8)
m.bitir()
