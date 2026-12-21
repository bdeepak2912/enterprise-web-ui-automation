"""
Root pytest conftest.

Behave invokes this project with the project root as the working directory,
which is how `utils.*` / `pages.*` absolute imports resolve. pytest does not
guarantee that, so this file puts the project root on sys.path before any
test module is collected. It carries no fixtures itself.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
