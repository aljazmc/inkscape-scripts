"""No id is used twice in the document of a project.

Run: python3 -m unittest discover tests/py -p test_ids_are_unique.py
"""
import unittest

import drawing


class IdsAreUniqueTest(unittest.TestCase):

    def test_ids_are_unique(self):
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                root = drawing.parse(drawing.document(project))
                ids = [e.get("id") for e in root.iter() if e.get("id")]
                repeated = sorted({i for i in ids if ids.count(i) > 1})
                self.assertEqual(repeated, [], "ids used twice")
