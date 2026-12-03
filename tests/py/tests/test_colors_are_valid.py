"""Every color in the document of a project is #rgb, #rrggbb, a url() or
a known name.

Run: python3 -m unittest discover tests/py -p test_colors_are_valid.py
"""
import unittest

import drawing
from document_checks import COLOR, COLOR_PROPERTIES, NAMED, properties


class ColorsAreValidTest(unittest.TestCase):

    def test_colors_are_valid(self):
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                root = drawing.parse(drawing.document(project))
                bad = []
                for element in root.iter():
                    for key, value in properties(element).items():
                        if key in COLOR_PROPERTIES and not value.startswith("url(") \
                                and value not in NAMED and not COLOR.match(value):
                            bad.append(f"{key}={value}")
                self.assertEqual(bad, [], "colors that aren't #rgb or #rrggbb")
