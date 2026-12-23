"""B21 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "sinsi", [("ara", .05, "can", .4), ("ara", by("s02") - .1, "boing", .5), ("nerede", [by("s05") + i * .26 for i in range(6)], "gum", .6), ("nerede", by("s05") + .1, "hisir", .6), ("kurabiye", by("s08") - .3, "yukari", .7), ("kurabiye", by("s08") - .05, "gum", 1.2), ("sobe", by("s09"), "pir", 1), ("sobe", by("s09") + .1, "alkis", .8), ("dongu", [.1 + i * .25 for i in range(8)], "tik", .5)], 5)
