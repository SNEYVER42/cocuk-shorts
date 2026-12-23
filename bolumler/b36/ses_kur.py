"""B36 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "deniz", [("carp", (.42, by("s03") - .22), "boing", 1.2), ("parla", .4, "plip", .8), ("parla", .5, "pir", .7), ("defne", [.1 + i * .3 for i in range(12)], "plip", .25), ("pit", .22, "plip", 1.4), ("pit", .4, "pat", .8), ("dongu", .45, "boing", 1.2)], 4)
