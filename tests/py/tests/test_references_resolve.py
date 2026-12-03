"""Every url(#...) and href in the document of a project names an id that
exists: a broken one silently drops the gradient, filter or clip.

Run: python3 -m unittest discover tests/py -p test_references_resolve.py
"""
import unittest

import drawing
from document_checks import URL, properties


class ReferencesResolveTest(unittest.TestCase):

    def test_references_resolve(self):
        # a broken url(#...) silently drops the gradient, filter or clip
        for project in drawing.each_project(self):
            with self.subTest(project=project):
                root = drawing.parse(drawing.document(project))
                ids = {e.get("id") for e in root.iter() if e.get("id")}
                broken = set()
                for element in root.iter():
                    for key, value in properties(element).items():
                        broken |= {f"{key}: #{target}" for target in URL.findall(value)
                                   if target not in ids}
                    for key in (f"{{{drawing.XLINK}}}href", "href"):
                        target = element.get(key, "")
                        if target.startswith("#") and target[1:] not in ids:
                            broken.add(f"href: {target}")
                self.assertEqual(sorted(broken), [], "references to ids that don't exist")
