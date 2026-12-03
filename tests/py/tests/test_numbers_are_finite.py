"""No number in the document of a project is nan or inf, which Python
writes and no SVG reader understands, and every path is well formed.

Run: python3 -m unittest discover tests/py -p test_numbers_are_finite.py
"""
import re
import unittest

import drawing
from document_checks import PATH, local


class NumbersAreFiniteTest(unittest.TestCase):

    def test_numbers_are_finite(self):
        # Python writes nan and inf, which no SVG reader understands
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                root = drawing.parse(drawing.document(project))
                bad = []
                for element in root.iter():
                    for key, value in element.attrib.items():
                        if re.search(r"\b(nan|inf)\b", value, re.IGNORECASE):
                            bad.append(f"<{local(element.tag)} {local(key)}={value[:40]}>")
                    if local(element.tag) == "path":
                        rest = PATH.sub("", element.get("d", ""))
                        if rest:
                            bad.append(f"<path d> has {rest[:20]!r}")
                self.assertEqual(bad, [])
