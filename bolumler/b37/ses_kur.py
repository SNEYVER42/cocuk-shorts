"""B37 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "caz", [("adim", .4, "pat", .5), ("adim", [by("s01") + i * .1 for i in range(6)], "tik", .2), ("dur", (.05, .15, .25), "tik", .25), ("alt", .05, "kagit", 1.4), ("alt", [.6 + i * .31 for i in range(9)], "kagit", .4), ("orgu", .3, "pir", 1), ("dongu", [.1 + i * .26 for i in range(8)], "kagit", .4)], -1)
