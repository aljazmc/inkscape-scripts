"""The picture of every project is neither black nor washed out, and has
contrast.

Needs Inkscape on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_is_exposed_and_has_contrast.py
"""
import unittest

import drawing
from picture import BRIGHT, CONTRAST_MIN, DARK, DPI, luminance


@unittest.skipUnless(drawing.INKSCAPE and drawing.pillow(), "needs inkscape and Pillow")
class IsExposedAndHasContrastTest(unittest.TestCase):

    def test_is_exposed_and_has_contrast(self):
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                image = drawing.rendered(project, DPI)
                stat = luminance(image)
                self.assertGreater(stat.mean[0], DARK, "the picture is black")
                self.assertLess(stat.mean[0], BRIGHT, "the picture is washed out")
                self.assertGreater(stat.stddev[0], CONTRAST_MIN, "the picture is flat")
