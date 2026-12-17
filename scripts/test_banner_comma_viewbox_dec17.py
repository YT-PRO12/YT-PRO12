"""SVG viewBox tokenization accepts valid comma and whitespace separators."""
import tempfile
import unittest
from pathlib import Path

from check_banner_accessibility import validate_banner

class BannerCommaViewBoxTests(unittest.TestCase):
    def test_valid_comma_separated_viewbox_and_accessible_labels(self):
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" '
            'viewBox="0,0,320,80"><title id="title">Profile banner</title>'
            '<desc id="desc">A developer profile banner</desc></svg>'
        )
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "banner.svg"
            path.write_text(svg, encoding="utf-8")
            validate_banner(path)

    def test_fractional_dimensions_and_negative_origin_are_allowed(self):
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" '
            'viewBox="-10.5,2,320.25,80.5"><title id="title">Profile banner</title>'
            '<desc id="desc">Description</desc></svg>'
        )
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "banner.svg"
            path.write_text(svg, encoding="utf-8")
            validate_banner(path)

if __name__ == "__main__":
    unittest.main()