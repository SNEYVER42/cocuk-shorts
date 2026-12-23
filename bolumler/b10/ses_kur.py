"""B10 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "kis", [("usu", [.05 + i * .09 for i in range(12)], "tik", .3), ("atki", by("s03") + .5, "hop", .6), ("atki", [by("s04") + i * .09 for i in range(12)], "tik", .3), ("batt", (.1, .25, .4), "pat", .6), ("batt", [.7 + i * .09 for i in range(12)], "tik", .3),
    ("yap", [by("s07") + 1.2 + .22 * i for i in range(3)], "pat", .9), ("yap", by("s07") + 1.75, "pir", .7), ("isin", .15, "pir", .9), ("isin", .2, "alkis", .7), ("dongu", [by("s01'") + i * .09 for i in range(12)], "tik", .3)], 0)
