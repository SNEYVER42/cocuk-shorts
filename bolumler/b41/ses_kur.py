"""B41 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "mars", [("cit", (.02, B.son("s01") + .2), "tik", 1.5), ("cit", (.1, B.son("s01") + .28), "can", .6), ("dizil", (.1, .2, .3, .4), "hop", .4), ("makine", .1, "boing", .6), ("hep", B.son("s07") + .15, "tik", 1.6), ("hep", B.son("s07") + .2, "pir", 1), ("hep", B.son("s07") + .3, "alkis", .8), ("dongu", .2, "hop", .7)], 3)
