"""B25 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "caz", [("renk", .22, "pir", 1), ("renk", .22, "boing", .6), ("taklit", [by("s03") + .4 + i * .35 for i in range(7)], "hop", .4), ("koyun", (.1, .3, .5), "pat", .3), ("defne", .1, "yukari", .4), ("defne", B.son("s06") + .1, "kagit", 1.2), ("defne", B.son("s06") + .3, "pir", .8), ("dongu", .05, "hisir", 1), ("dongu", .45, "boing", .5)], 1)
