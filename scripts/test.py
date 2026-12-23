"""Tests a project: builds its SVG document, then runs the universal tests of
tests/, which every project passes, and its own tests of
scripts/<project>/tests/. A test is a function test_<what>(svg, project_dir)
of a file test_<what>.py, svg the root element of the parsed document.

    PROJECT=<project> python3 scripts/test.py"""

import importlib.util
import os
import runpy
import sys
import xml.etree.ElementTree as ET

SCRIPTS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPTS)


def project():
    name = os.environ.get("PROJECT")
    if not name:
        sys.exit("usage: PROJECT=<project> python3 scripts/test.py")
    project_dir = os.path.join(SCRIPTS, name)
    script = os.path.join(project_dir, name.rsplit("-", 1)[-1] + ".py")
    if not os.path.isfile(script):
        sys.exit(f"project not found: {project_dir}")
    return script, project_dir


def tests(folder):
    """The test functions of the test_*.py files of a folder, in order."""
    if not os.path.isdir(folder):
        return []
    found = []
    for file in sorted(os.listdir(folder)):
        if file.startswith("test_") and file.endswith(".py"):
            path = os.path.join(folder, file)
            spec = importlib.util.spec_from_file_location(file[:-3], path)
            test_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(test_module)
            found += [(f"{file}::{name}", getattr(test_module, name))
                      for name in vars(test_module)
                      if name.startswith("test_")]
    return found


script, project_dir = project()
own = tests(os.path.join(project_dir, "tests"))
if not own:
    sys.exit(f"no test in scripts/{os.path.basename(project_dir)}/tests/")
document, _ = runpy.run_path(script)["load_project"]("build")
svg = ET.fromstring(document)
for name, test in tests(os.path.join(ROOT, "tests")) + own:
    test(svg, project_dir)
    print(f"  {name}: ok")
print(f"{os.path.basename(project_dir)}: ok")
