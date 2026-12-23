"""B13 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "sinsi", [("horla", [i * 1.9 for i in range(4)], "horul", 1.2), ("horla", [i * 1.9 for i in range(4)], "ruzgar", .6), ("cek", [.95 + i * 1.9 for i in range(3)], "horul", 1), ("cek", [i * .95 for i in range(6)], "ruzgar", .5), ("kabuk", (0, 1.9, 3.8), "horul", .6), ("fare", .1, "hop", .6), ("besik", by("s09") + 1.0, "boing", .5), ("besik", by("s09") + 1.2, "pir", .7),
    ("dongu", [i * 1.9 for i in range(3)], "horul", 1.2), ("dongu", [i * 1.9 for i in range(3)], "ruzgar", .5)], 0)
