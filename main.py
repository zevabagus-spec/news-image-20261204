#!/usr/bin/env python3
"""Copy the finished front page to the grader's output directory.

The entry image is the entry.png beside this file; this program only
copies it, so both grader runs write byte-identical output. Standard
library only, no network.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
/output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT_DIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT_DIR / "entry.png")
print("wrote entry.png", file=sys.stderr)
