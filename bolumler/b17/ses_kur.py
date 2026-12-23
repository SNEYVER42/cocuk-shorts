"""B17 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "caz", [("koltuk", .05, "hisir", .5), ("yagar", [.05 + i * .17 for i in range(20)], "plip", .22), ("yagar", [by("s04") - .35 + .1 * i for i in range(4)], "hop", .5), ("uzgun", (.9, 2.1), "plip", .5), ("gidik", [by("s06") + i * .12 for i in range(12)], "tik", .25), ("gidik", by("s07") + .3, "yukari", .7), ("gidik", by("s07") + .1, "pir", .7),
    ("veda", .1, "pir", .5), ("dongu", [.05 + .13 * i for i in range(6)], "hop", .5)], -3)
