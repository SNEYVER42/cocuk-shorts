"""B05 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "polka", [("dur", (.05, .2, .35), "cuf", .8), ("dur", .5, "gum", 1.2), ("dur", .5, "asagi", .4), ("iz", (.1, .5), "pir", .5), ("gec", [i * .55 for i in range(8)], "tik", .25),
    ("gecti", .25, "alkis", 1), ("gecti", .25, "pir", .7), ("gecti", (.9, 1.1, 1.3, 1.5), "cuf", .9), ("dongu", by("s12") - .1, "gum", 1.1), ("dongu", by("s11") + .5, "hop", .5)], 2)
