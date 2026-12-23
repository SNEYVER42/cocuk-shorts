"""B33 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "caz", [("agac", .05, "boing", .6), ("agac", [by("s02") + .12 * i for i in range(1, 4)], "hop", .7), ("islak", [.2 + i * .5 for i in range(8)], "plip", .5), ("cinar", .1, "ruzgar", .5), ("cinar", by("s07") + .4, "ruzgar", 1), ("yuru", [i * .63 for i in range(5)], "pat", .2), ("dongu", .1, "boing", .8)], 0)
