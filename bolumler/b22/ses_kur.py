"""B22 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "polka", [("cikar", (.25, by("s02") + .1, by("s02") + .55, by("s02") + 1.0), "hop", .6), ("kule", [.05 + i * .09 for i in range(10)], "tik", .4), ("kule", by("s04") - .25, "asagi", .6), ("kule", [by("s04") + i * .15 for i in range(6)], "pat", .4), ("herkes", (.4, .55, .7), "boing", .5), ("fare", by("s06") - .25, "boing", .8), ("dongu", .25, "hop", .7)], -3)
