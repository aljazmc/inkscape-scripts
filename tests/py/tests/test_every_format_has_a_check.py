"""Every format of project.sh, and svg, has a check in export_checks.py, so
a new format can't go untested.

Needs Inkscape on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_every_format_has_a_check.py
"""
import unittest

import drawing
from export_checks import Checks, formats


@unittest.skipUnless(drawing.INKSCAPE and drawing.pillow(), "needs inkscape and Pillow")
class EveryFormatHasACheckTest(unittest.TestCase):

    def test_every_format_has_a_check(self):
        missing = [f for f in formats() if not hasattr(Checks, "check_" + f)]
        self.assertEqual(missing, [], "formats without a check in export_checks.py")
