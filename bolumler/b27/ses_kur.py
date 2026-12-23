"""B27 müzik ve efektleri."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import B, by  # noqa: E402,F401
from miks import kur  # noqa: E402

kur(B, "kis", [("yuru", [.1 + i * .26 for i in range(12)], "kagit", .4), ("zipla", [by("s03") + .7, by("s03") + 1.1], "pat", .7), ("zipla", [by("s04") + i * .35 for i in range(4)], "hop", .4), ("cik", .4, "boing", .8), ("cik", .45, "pir", .7), ("dongu", [.15 + .25 * i for i in range(4)], "gum", .9)], -2)
