"""B39 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "polka", [("gec", [i * .14 for i in range(30)], "tik", .16), ("dolan", [i * .14 for i in range(24)], "tik", .16), ("dolan", by("s04") - .4, "hop", .6), ("kovala", [i * .14 for i in range(24)], "tik", .16), ("kovala", by("s07") + .05, "pat", .6), ("kelebek", .05, "yukari", .6), ("kelebek", .55, "pir", 1.1), ("dongu", [.1 + i * .3 for i in range(8)], "kagit", .3)], -2)
