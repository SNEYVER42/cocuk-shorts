"""B32 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "polka", [("karis", (by("s01") - .1, by("s03") - .1), "hop", .8), ("tren", (.1, .3, .5), "cuf", .8), ("tren", by("s05") - .1, "hop", .7), ("serce", .1, "plip", .6), ("serce", B.son("s08") + .15, "yukari", .6), ("serce", B.son("s08") + .6, "pir", .9), ("dongu", by("s10") - .1, "hop", .8), ("dongu", by("s10"), "cuf", .5)], 5)
