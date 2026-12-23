"""B07 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "deniz", [("kac", [.1 + i * .23 for i in range(11)], "plip", .25), ("kac", .05, "ruzgar", .5), ("konus", [.1 + i * .31 for i in range(9)], "plip", .2), ("damla", .05, "asagi", .5), ("damla", .55, "plip", 1.2), ("damla", .6, "pir", .5),
    ("yuzer", .3, "plip", .8), ("yuzer", .6, "pir", .8), ("tur", .15, "hop", .5), ("tur", .7, "alkis", .7), ("dongu", .05, "asagi", .5), ("dongu", by("s09") + 1.75, "plip", 1)], 0)
