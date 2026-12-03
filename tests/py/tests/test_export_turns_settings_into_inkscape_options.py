"""export() of scripts/common.py turns its settings into the options of
Inkscape, with Inkscape replaced by a stand-in.

Run: python3 -m unittest discover tests/py -p test_export_turns_settings_into_inkscape_options.py
"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from load_common import common


class ExportTurnsSettingsIntoInkscapeOptionsTest(unittest.TestCase):

    def test_export_turns_settings_into_inkscape_options(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp, "drawing.pdf")

            def inkscape(args, **kwargs):
                output.write_bytes(b"%PDF")  # Inkscape wrote the file
                return mock.Mock(returncode=0, stderr=b"")

            with mock.patch.object(common.subprocess, "run",
                                   side_effect=inkscape) as run:
                common.export("<svg/>", str(output), pdf_version=1.5,
                              text_to_path=True)

        args, kwargs = run.call_args
        self.assertEqual(args[0], [
            "inkscape", "--pipe", "--export-overwrite",
            f"--export-filename={output}",
            "--export-pdf-version=1.5",
            "--export-text-to-path",
        ])
        self.assertEqual(kwargs["input"], b"<svg/>")
