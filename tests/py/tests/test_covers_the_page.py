"""The picture of every project covers its page, without transparent
holes.

Needs Inkscape on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_covers_the_page.py
"""
import unittest

import drawing
from picture import DPI, TRANSPARENT_MAX


@unittest.skipUnless(drawing.INKSCAPE and drawing.pillow(), "needs inkscape and Pillow")
class CoversThePageTest(unittest.TestCase):

    def test_covers_the_page(self):
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                image = drawing.rendered(project, DPI)
                alpha = image.getchannel("A")
                transparent = alpha.histogram()[0] / (image.width * image.height)
                self.assertLessEqual(transparent, TRANSPARENT_MAX,
                                     f"{transparent:.1%} of the page is transparent")
