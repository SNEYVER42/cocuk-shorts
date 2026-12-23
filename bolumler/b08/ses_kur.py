"""B08 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "kosu", [("gel", (.05, .2, .35), "pat", .5), ("gel", .5, "gum", 1.2), ("cek", .15, "yukari", .5), ("cek", by("s04") - .2, "ruzgar", .9), ("cek", [by("s04") + i * .2 for i in range(7)], "pat", .3), ("dik", [.2 + i * .78 for i in range(5)], "kagit", .5),
    ("ort", .1, "ruzgar", .7), ("ort", .9, "pir", .8), ("dongu", .05, "horul", .4), ("dongu", by("s08") - .35, "boing", 1), ("dongu", (by("s08") + .25, by("s08") + .75), "pat", .7)], -2)
