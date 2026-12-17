"""The accessibility gate rejects malformed XML and nonnumeric viewBox tokens."""
import tempfile
import unittest
from pathlib import Path

from check_banner_accessibility import validate_banner

class BannerXmlIntegrityTests(unittest.TestCase):
    def assert_invalid(self, svg, message):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "broken.svg"
            path.write_text(svg, encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, message):
                validate_banner(path)

    def test_rejects_incomplete_viewbox(self):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" viewBox="0 0 10"><title id="title">Title</title><desc id="desc">Description</desc></svg>'
        self.assert_invalid(svg, "viewBox must contain four numbers")

    def test_rejects_nonnumeric_viewbox_coordinate(self):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" viewBox="0 0 ten 10"><title id="title">Title</title><desc id="desc">Description</desc></svg>'
        self.assert_invalid(svg, "invalid responsive viewBox")

    def test_malformed_xml_propagates_parse_error(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "broken.svg"
            path.write_text("<svg><title>", encoding="utf-8")
            with self.assertRaises(Exception):
                validate_banner(path)

if __name__ == "__main__":
    unittest.main()