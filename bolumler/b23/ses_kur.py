"""B23 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "kosu", [("kat", (.35, B.son("s01") + .30), "kagit", 1.3), ("kat", (.4, B.son("s01") + .35), "asagi", .5), ("bin", [i * .19 for i in range(16)], "tik", .35), ("iz", .15, "pir", .5), ("ac", (.15, .5), "kagit", 1.2), ("ac", .6, "pir", 1), ("dongu", .35, "kagit", 1.3), ("dongu", .4, "asagi", .5)], 4)
