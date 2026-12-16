"""Reject malformed SVG accessibility metadata and nonfinite geometry."""
import tempfile
import unittest
from pathlib import Path

from check_banner_accessibility import validate_banner


class BannerValidatorFailureTests(unittest.TestCase):
    def assert_invalid(self, source, message):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "invalid.svg"
            path.write_text(source, encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, message):
                validate_banner(path)

    def test_requires_image_role_and_both_label_references(self):
        self.assert_invalid(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><title id="title">Banner</title></svg>',
            "missing image role",
        )
        self.assert_invalid(
            '<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title" viewBox="0 0 10 10"><title id="title">Banner</title></svg>',
            "missing label references",
        )

    def test_rejects_missing_and_zero_sized_viewboxes(self):
        prefix = '<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc"><title id="title">Banner</title><desc id="desc">Description</desc>'
        self.assert_invalid(prefix + "</svg>", "viewBox must contain four numbers")
        zero_area = prefix.replace("<desc", 'viewBox="0 0 0 10"><desc')
        self.assert_invalid(zero_area + "</svg>", "viewBox dimensions must be positive")

if __name__ == "__main__":
    unittest.main()