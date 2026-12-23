"""B09 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "mars", [("yat", .1, "ruzgar", 1), ("yat", by("s02") - .2, "gum", 1.3), ("yat", by("s02") - .15, "kagit", 1), ("kaldir", by("s04") + .5, "yukari", .4), ("sapka", .35, "boing", 1), ("sapka", .35, "pat", .8), ("sapka", (1.0, 1.7, 2.4), "tik", .3),
    ("ac", [by("s07") - .45 + .16 * i for i in range(9)], "hop", .55), ("ac", by("s07") + .3, "pir", .7), ("dongu", B.son("s08") - .1, "ruzgar", .7), ("dongu", B.son("s08") + .45, "gum", 1.3), ("dongu", B.son("s08") + .5, "kagit", 1)], 0)
