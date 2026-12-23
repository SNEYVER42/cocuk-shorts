"""B02 sesleri: şaşkın vals (ters ev), kitapta müzik kutusu."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402
from miks import Miks, akordeon, boing, can, gum, hisir, islik, kagit, kayan, tel, tik  # noqa: E402,F401

m = Miks(B)
m.muzik(168, dict(tavan=("C", "Am"), cam=("F", "G"), kitap=("C", "F"), don=("G",), minder=("C", "G"), dongu=("F", "G")),
        (84, None, 79, 81, 79, None, 77, None, 74, 76, None, None, 79, None, 76, 77, 76, None, 74, None, 71, 72, None, None), can, 3)
# elma: kayarak yukarı, tepeye çarpış, iki sekiş
m.e(kayan(350, 1250, .60), "tavan", .32, .30)
for t, g in ((1.03, .9), (1.72, .5), (2.40, .25)):
    m.e(gum(.3, 110), "tavan", t, g)
    m.e(tik(620), "tavan", t, .4 * g)
m.e(hisir(.35), "cam", 0, .35)
for k in range(8):
    m.e(tik(300 + 40 * (k % 2)), "cam", .35 + k * .35, .22)
m.e(hisir(.9, 300, 3500), "kitap", .05, .55)
m.e(can(88), "kitap", 1.0, .16)
m.e(hisir(.95, 400, 5000), "don", .10, .9)
m.e(kayan(900, 280, .95), "don", .12, .16)
m.e(gum(.3, 95), "don", 1.02, .6)
m.e(kayan(1100, 320, 1.2), "minder", .1, .14)
for t in (1.35, 1.52):
    m.e(boing(), "minder", t, .55)
    m.e(gum(.35, 80), "minder", t, .7)
for k in range(5):
    m.e(boing(220, 520, .28), "minder", by("s06") + k * .30, .22)
m.e(kagit(.4), "dongu", .55, .9)
m.e(can(76), "dongu", 1.05, .16)
m.e(can(75), "dongu", 1.20, .16)
m.e(hisir(.8, 300, 3500), "dongu", 2.95, .5)
m.bitir()
