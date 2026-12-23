"""B14 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "ninni", [("or", [.1 + i * .22 for i in range(10)], "tik", .3), ("cek", .3, "yukari", .6), ("cek", .35, "ruzgar", .4), ("ay", .1, "hisir", .6), ("ay", .3, "pir", 1), ("parlak", .05, "yukari", .7), ("parlak", .1, "pir", .7),
    ("kis", B.son("s07") + .1, "tik", 1.4), ("kis", B.son("s07") + .1, "asagi", .5), ("uyku", .3, "can", .5), ("dongu", by("s09") + .15, "hisir", .6), ("dongu", by("s09") + .3, "pir", .4)], 2)
