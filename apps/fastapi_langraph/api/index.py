from pathlib import Path
import sys

# Ensure the project root is on Python's path so `from app import app` works
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import app
