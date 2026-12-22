"""Run the local review module from a complete checkout."""
from pathlib import Path
import runpy
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    runpy.run_module("sales_content_review.route", run_name="__main__")
