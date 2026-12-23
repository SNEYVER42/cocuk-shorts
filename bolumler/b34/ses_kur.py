"""B34 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "vals", [("dus", .30, "tik", 1.2), ("dus", .35, "asagi", .7), ("dus", 1.0, "pat", 1), ("takil", .5, "pat", .8), ("bul", .2, "tik", .6), ("tak", .05, "ruzgar", .5), ("tak", .80, "tik", 1.4), ("tak", .85, "pir", 1), ("dongu", .35, "tik", 1.4), ("dongu", .4, "boing", .7)], -3)
