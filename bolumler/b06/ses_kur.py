"""B06 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "ninni", [("yok", .05, "hop", .5), ("yok", .3, "hop", .4), ("isilti", (.1, 1.2), "pir", .4), ("uyku", (.1, 1.4), "horul", .35), ("uyku", .05, "hisir", .6),
    ("sabah", .05, "yukari", .7), ("sabah", .35, "pir", 1), ("dongu", .05, "asagi", .6), ("dongu", by("s09") - .25, "tik", .5)], 0)
