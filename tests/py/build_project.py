"""Build the project named by $PROJECT, as project.sh runs it but with its
output directory in a temporary folder, and write its SVG document to
stdout. It runs in a process of its own, as the projects share module names.

For drawing.py: PROJECT=<project> python3 tests/py/build_project.py
"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from common import load_project

document, _ = load_project(tempfile.mkdtemp())
sys.stdout.write(document)
