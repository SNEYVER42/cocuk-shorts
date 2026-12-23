"""B16 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "kosu", [("kac", [i * .143 for i in range(22)], "tik", .3), ("sapka", .02, "yukari", .5), ("sapka", .3, "boing", .7), ("sapka", [by("s04") - .3 + i * .143 for i in range(12)], "tik", .3), ("catla", [by("s05") + i * .25 for i in range(5)], "tik", .7), ("catla", by("s06") - .4, "kagit", 1.2), ("catla", by("s06") - .35, "pir", 1),
    ("orman", by("s08") + .5, "hop", .5), ("orman", by("s09") - .2, "pir", .4), ("dongu", by("s10") - .35, "hop", .7), ("dongu", [by("s10") + i * .143 for i in range(12)], "tik", .3)], 5)
