"""B18 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "deniz", [("gel", [i * .3 for i in range(8)], "plip", .2), ("gel", .1, "can", .4), ("isaret", [by("s03") + a for a in (.05, .48, .9)], "can", .8), ("isaret", [B.son("s03") - .55 + .22 * i for i in range(3)], "plip", .8), ("kuyruk", .1, "hisir", .4), ("gosteri", .05, "pir", 1), ("gosteri", by("s05") + 1, "alkis", .6), ("gosteri", by("s07") - .1, "hop", .8),
    ("dongu", .55, "asagi", .8), ("dongu", .55, "tik", 1), ("dongu", by("s08") + 1.35, "can", .4)], -3)
