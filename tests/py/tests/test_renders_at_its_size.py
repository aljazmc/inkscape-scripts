"""Inkscape renders every project at the size of its document, at a quarter
of the 96 dpi of the png export.

Needs Inkscape on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_renders_at_its_size.py
"""
import re
import unittest

import drawing
from picture import DPI


@unittest.skipUnless(drawing.INKSCAPE and drawing.pillow(), "needs inkscape and Pillow")
class RendersAtItsSizeTest(unittest.TestCase):

    def test_renders_at_its_size(self):
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                image = drawing.rendered(project, DPI)
                root = drawing.parse(drawing.document(project))
                width, height = (float(re.sub("px$", "", root.get(k))) for k in ("width", "height"))
                expected = (round(width * DPI / 96), round(height * DPI / 96))
                for got, want in zip(image.size, expected):
                    self.assertLessEqual(abs(got - want), 1, f"rendered {image.size}, expected {expected}")
