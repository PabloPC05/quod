"""API local de Quod sobre los adaptadores de engine/."""

import sys
from pathlib import Path

# Los adaptadores comparten clases e importan sus dependencias por nombre corto.
_engine = str(Path(__file__).resolve().parents[1])
if _engine not in sys.path:
    sys.path.insert(0, _engine)

from .app import create_app

__all__ = ["create_app"]
