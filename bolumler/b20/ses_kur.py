"""B20 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "ninni", [("son", (.25, .48), "tik", 1), ("son", .48, "asagi", .5), ("son", by("s02") - .3, "can", .5), ("tek", [by("s04") - .1 + .12 * i for i in range(9)], "plip", .3), ("resim", .1, "pir", .9), ("resim", by("s06") - .3, "pir", .6), ("biz", .1, "yukari", .5), ("biz", .5, "pir", .8), ("ev", (.05, .15, .25), "hop", .5), ("ev", by("s08") + .95, "pir", 1), ("dongu", (.55, .78), "tik", 1), ("dongu", .78, "asagi", .5)], -2)
