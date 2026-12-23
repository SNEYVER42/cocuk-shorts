"""B31 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "ninni", [("isir", .05, "can", .5), ("isir", by("s02") - .1, "tik", .5), ("fare", (.1, .25, .4), "kagit", .5), ("yorgan", .15, "hisir", .7), ("yorgan", .3, "pir", .6), ("yorgan", B.son("s06"), "hisir", .6), ("dongu", .05, "yukari", .6), ("dongu", .5, "tik", .8)], 1)
