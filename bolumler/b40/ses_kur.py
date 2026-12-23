"""B40 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "deniz", [("yerde", .05, "pir", .6), ("salla", (.3, .8), "can", .4), ("topla", .1, "kagit", 1.3), ("topla", .3, "hisir", .8), ("gule", .3, "can", .4), ("dongu", .05, "kagit", 1), ("dongu", by("s08") - .15, "boing", .7)], -2)
