"""Every export script writes a valid file of its format, checked by what
is inside it (see export_checks.py). The exports run on a temporary copy
of scripts/, as project.sh runs them, so nothing is written into the
repository. They take about 20 seconds a project.

Needs Inkscape on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_exports_are_valid.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import drawing
from export_checks import Checks, formats, output


@unittest.skipUnless(drawing.INKSCAPE and drawing.pillow(), "needs inkscape and Pillow")
class ExportsAreValidTest(unittest.TestCase):

    def test_exports_are_valid(self):
        checks = Checks(self)
        self.assertTrue(drawing.projects(), "no projects")
        for project in drawing.projects():
            root = None
            with self.subTest(project=project):
                root = drawing.parse(drawing.document(project))
            if root is None:
                continue
            with tempfile.TemporaryDirectory() as tmp:
                shutil.copytree(drawing.SCRIPTS, Path(tmp, "scripts"),
                                ignore=shutil.ignore_patterns("__pycache__"))
                for format in formats():
                    with self.subTest(project=project, format=format):
                        script = "savesvg.py" if format == "svg" else f"export{format}.py"
                        result = subprocess.run(
                            [sys.executable, f"scripts/{script}"], cwd=tmp,
                            capture_output=True, text=True, timeout=300, check=False,
                            env={**os.environ, "PROJECT": project, "PYTHONPATH": "scripts",
                                 "PYTHONDONTWRITEBYTECODE": "1"})
                        self.assertEqual(result.returncode, 0, result.stderr[-2000:])
                        path = output(tmp, project, format)
                        self.assertTrue(path.is_file(), f"no {path.name}")
                        self.assertGreater(path.stat().st_size, 0, f"{path.name} is empty")
                        getattr(checks, "check_" + format)(path, root)
