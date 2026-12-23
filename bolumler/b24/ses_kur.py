"""B24 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "sinsi", [("say", B.son("s07") - .25, "boing", .7), ("say", [by("s06") + .05 + .42 * i for i in range(3)], "can", .5), ("cik", (.1, .25), "kagit", 1.2), ("cik", .45, "pir", 1), ("dongu", by("s12") - .15, "horul", .6), ("dongu", by("s12") - .1, "gum", .9)], 3)
