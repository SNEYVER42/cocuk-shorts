"""B11 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "caz", [("hik", (.05, by("s01"), by("s03") - .1), "boing", .6), ("hik", (by("s01") + .42, by("s03") + .32), "pat", .7), ("konf", .15, "gum", .7), ("konf", .15, "pir", 1), ("konf", by("s05") - .3, "hop", .4), ("ac", by("s07") - .45, "yukari", .6), ("ac", by("s07") + .8, "pir", .8), ("ac", by("s07") + .75, "boing", .5),
    ("resim", (.15, .3, .45, .6), "kagit", .7), ("resim", .75, "pir", 1), ("dongu", (by("s01'"), by("s10") + .5), "boing", .7)], 0)
