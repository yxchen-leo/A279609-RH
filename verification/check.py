"""Compatibility entry point for readers of earlier versions."""

import runpy
from pathlib import Path

if __name__ == "__main__":
    runpy.run_path(
        str(Path(__file__).resolve().parents[1] / "scripts/check_computations.py"),
        run_name="__main__",
    )
