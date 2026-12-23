"""B12 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "kosu", [("kac", (.05, .2, .35, .5), "kagit", .7), ("kac", [.9 + i * .39 for i in range(4)], "hop", .4), ("kurba", .55, "kagit", 1), ("kurba", [.85 + i * .6 for i in range(4)], "boing", .5), ("kus", .22, "kagit", 1), ("kus", by("s05") - .3, "yukari", .6), ("kon", (.1, .3, .5, .7), "kagit", .35), ("kon", 1.4, "hop", .5),
    ("resim", .1, "kagit", 1), ("resim", .35, "pir", 1), ("dongu", (.2, .4, .6), "kagit", .6), ("dongu", [by("s09") + i * .39 for i in range(4)], "hop", .4)], 3)
