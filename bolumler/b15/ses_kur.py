"""B15 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "vals", [("kayip", .05, "asagi", .5), ("kovala", .05, "ruzgar", .6), ("kovala", [.1 + i * .35 for i in range(8)], "hop", .25), ("yuva", .1, "hisir", .4), ("yuva", (.2, .4, .6), "plip", .3), ("tamam", by("s09") - .55, "yukari", .7), ("tamam", by("s09") - .1, "pir", 1), ("tamam", by("s09"), "alkis", .8), ("dongu", .3, "asagi", .7), ("dongu", .3, "kagit", .7)], 2)
