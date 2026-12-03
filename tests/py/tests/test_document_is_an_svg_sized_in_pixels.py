"""Every project builds an SVG document sized in pixels, with a viewBox of
0 0 width height, so one user unit is one pixel, as the exports assume.

Run: python3 -m unittest discover tests/py -p test_document_is_an_svg_sized_in_pixels.py
"""
import unittest

import drawing


class DocumentIsAnSvgSizedInPixelsTest(unittest.TestCase):

    def test_document_is_an_svg_sized_in_pixels(self):
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                root = drawing.parse(drawing.document(project))
                self.assertEqual(root.tag, f"{{{drawing.SVG}}}svg")
                width, height = root.get("width"), root.get("height")
                self.assertRegex(width or "", r"^\d+(\.\d+)?(px)?$", "width in pixels")
                self.assertRegex(height or "", r"^\d+(\.\d+)?(px)?$", "height in pixels")
                # so one user unit is one pixel, as the exports assume
                box = [float(v) for v in root.get("viewBox", "").replace(",", " ").split()]
                self.assertEqual(box, [0, 0, float(width.rstrip("px")), float(height.rstrip("px"))],
                                 "viewBox must be 0 0 width height")
