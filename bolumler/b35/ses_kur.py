"""B35 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "mars", [("paket", .05, "pir", .5), ("gul", .1, "can", .4), ("ac", .1, "hisir", .8), ("ac", .30, "gum", 1), ("ac", .32, "pir", 1.1), ("ac", .4, "alkis", 1), ("ac", by("s07"), "alkis", .7), ("dongu", .35, "kagit", 1.2), ("dongu", .38, "boing", .7)], 2)
