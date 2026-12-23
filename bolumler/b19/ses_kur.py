"""B19 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "kis", [("fren", .02, "asagi", .6), ("fren", .4, "boing", .6), ("yakin", .1, "can", .4), ("yaprak", by("s05") + 1.5, "hop", .6), ("yaprak", by("s05") + 1.55, "can", .5), ("damla", .3, "plip", .9), ("damla", 1.1, "asagi", .4), ("damla", 1.95, "plip", 1), ("cicek", .1, "yukari", .6), ("cicek", .4, "pir", 1), ("dongu", .1, "pir", .7), ("dongu", by("s01'") - .1, "boing", .7)], 2)
