"""B29 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "sinsi", [("kapi", by("s02") - .4, "ruzgar", .8), ("kapi", (by("s02") - .4, B.son("s02") + .15, by("s03") - .28), "tik", 1), ("kapi", by("s03") - .2, "plip", .9), ("ay", (.15, B.son("s05") + .25), "tik", 1), ("ay", .3, "can", .6), ("arka", (.1, .7, 1.3), "kagit", .6), ("dongu", .3, "tik", 1), ("dongu", .5, "pir", .6)], 0)
