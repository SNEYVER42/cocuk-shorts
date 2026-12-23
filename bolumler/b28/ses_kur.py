"""B28 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "vals", [("sari", (.55, B.son("s02") + .35), "yukari", .6), ("sari", (.6, B.son("s02") + .4), "hisir", 1), ("kac", [.1 + i * .3 for i in range(7)], "hop", .35), ("kagit", .1, "kagit", 1), ("kagit", .2, "yukari", .4), ("kagit", by("s07"), "pir", .9), ("dongu", .4, "boing", .7)], 3)
