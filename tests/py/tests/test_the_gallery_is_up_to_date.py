"""The pictures of a project in gallery/ match its drawing.

Needs Inkscape on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_the_gallery_is_up_to_date.py
"""
import unittest

import drawing
from picture import DPI, GALLERY_MAX, difference


@unittest.skipUnless(drawing.INKSCAPE and drawing.pillow(), "needs inkscape and Pillow")
class TheGalleryIsUpToDateTest(unittest.TestCase):

    def test_the_gallery_is_up_to_date(self):
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                image = drawing.rendered(project, DPI)
                for path in sorted((drawing.ROOT / "gallery").glob(f"{project}.*")):
                    if path.suffix == ".svg":
                        shown = drawing.render(path.read_text(), DPI)
                    else:
                        from PIL import Image
                        with Image.open(path) as picture:
                            shown = picture.convert("RGBA").resize(image.size)
                    self.assertLess(difference(image, shown), GALLERY_MAX,
                                    f"{path.name} no longer matches the drawing")
