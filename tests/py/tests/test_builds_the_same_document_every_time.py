"""A project builds the same document every time.

Run: python3 -m unittest discover tests/py -p test_builds_the_same_document_every_time.py
"""
import unittest

import drawing


class BuildsTheSameDocumentEveryTimeTest(unittest.TestCase):

    def test_builds_the_same_document_every_time(self):
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                text = drawing.document(project)
                self.assertEqual(drawing.build(project), text,
                                 "a second build gave another document")
