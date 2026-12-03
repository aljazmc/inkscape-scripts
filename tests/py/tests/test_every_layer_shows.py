"""Hiding any layer of a project visibly changes its picture: a layer that
changes nothing is hidden, covered or off the page.

Needs Inkscape on the PATH and Pillow; skipped without them.

Run: python3 -m unittest discover tests/py -p test_every_layer_shows.py
"""
import unittest

import drawing
from picture import DPI, LAYER_MIN, changed, without_layer


@unittest.skipUnless(drawing.INKSCAPE and drawing.pillow(), "needs inkscape and Pillow")
class EveryLayerShowsTest(unittest.TestCase):

    def test_every_layer_shows(self):
        # a layer that changes nothing is hidden, covered or off the page
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                image = drawing.rendered(project, DPI)
                text = drawing.document(project)
                for child in drawing.parse(text):
                    label = child.get(f"{{{drawing.INKSCAPE_NS}}}label")
                    if not label:
                        continue
                    hidden = drawing.render(without_layer(text, child.get("id")), DPI)
                    share = changed(image, hidden)
                    self.assertGreater(share, LAYER_MIN,
                                       f"hiding the layer {label} changes {share:.2%} of the picture")
