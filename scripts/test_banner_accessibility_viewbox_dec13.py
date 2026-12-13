"""Boundary tests for accessible, responsive SVG profile banners."""
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_banner_accessibility import validate_banner


VALID = '<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" viewBox="0 0 100 50"><title id="title">Banner</title><desc id="desc">Profile banner</desc></svg>'


class BannerViewBoxTests(unittest.TestCase):
    def validate_markup(self, markup):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "fixture.svg"
            path.write_text(markup, encoding="utf-8")
            validate_banner(path)

    def test_accepts_positive_four_dimension_viewbox(self):
        self.validate_markup(VALID)

    def test_rejects_malformed_or_non_positive_viewbox(self):
        for value in ("0 0 100", "0 0 0 50", "0 0 -1 50", "0 0 NaN 50", "0 0 inf 50"):
            with self.subTest(viewBox=value):
                markup = VALID.replace('viewBox="0 0 100 50"', f'viewBox="{value}"')
                with self.assertRaises(AssertionError):
                    self.validate_markup(markup)


if __name__ == "__main__":
    unittest.main()
