"""B26 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "vals", [("yag", .05, "pir", .5), ("yag", by("s02") - .2, "hop", .5), ("tut", .3, "can", .7), ("delgec", [i * .286 for i in range(16)], "tik", .9), ("delgec", by("s07"), "alkis", .7), ("delgec", by("s07"), "pir", .8), ("dongu", (.3, .4, .5), "tik", .8)], -1)
