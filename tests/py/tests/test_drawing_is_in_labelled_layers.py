"""Everything a project draws is in an Inkscape layer with a label of its
own, so the layers show in Inkscape and the tar export splits them.

Run: python3 -m unittest discover tests/py -p test_drawing_is_in_labelled_layers.py
"""
import unittest

import drawing
from document_checks import local


class DrawingIsInLabelledLayersTest(unittest.TestCase):

    def test_drawing_is_in_labelled_layers(self):
        # so the layers show in Inkscape and the tar export splits them
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                root = drawing.parse(drawing.document(project))
                labels = []
                for child in root:
                    if local(child.tag) in ("defs", "metadata", "namedview", "title", "desc"):
                        continue
                    self.assertEqual(local(child.tag), "g", f"<{local(child.tag)}> outside the layers")
                    self.assertEqual(child.get(f"{{{drawing.INKSCAPE_NS}}}groupmode"), "layer",
                                     f"group {child.get('id')} is not a layer")
                    label = child.get(f"{{{drawing.INKSCAPE_NS}}}label")
                    self.assertTrue(label, f"layer {child.get('id')} has no label")
                    labels.append(label)
                self.assertTrue(labels, "no layers")
                self.assertEqual(len(labels), len(set(labels)), f"layer labels repeat: {labels}")
