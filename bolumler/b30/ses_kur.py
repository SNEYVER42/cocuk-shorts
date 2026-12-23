"""B30 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "polka", [("don", .02, "tik", 1), ("goz", .15, "tik", .8), ("goz", [by("s04") + .3 + i * .12 for i in range(8)], "tik", .3), ("dans", .1, "pir", 1), ("dans", .2, "alkis", .8), ("dongu", (.05, .25), "hop", .5), ("dongu", .5, "tik", 1.4)], 5)
