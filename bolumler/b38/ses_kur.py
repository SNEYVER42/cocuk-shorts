"""B38 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "kosu", [("sepet", [.05 + i * .1 for i in range(8)], "tik", .3), ("sepet", .3, "ruzgar", .8), ("sepet", by("s03") - .3, "boing", .9), ("golge", by("s05") - .3, "yukari", .6), ("golge", [by("s06") + i * .24 for i in range(6)], "hisir", .4), ("kar", (.05, .15, .25), "kagit", .8), ("kar", .4, "pir", 1), ("kay", (.0, .9), "ruzgar", .7), ("kay", .1, "yukari", .4), ("dongu", .3, "ruzgar", .8)], -4)
