"""Validate the intrinsic geometry of repository-hosted profile banners."""
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]

class ProfileSvgContractTests(unittest.TestCase):
    def test_desktop_and_mobile_banners_have_positive_viewboxes(self):
        for name in ("profile-banner.svg","profile-banner-mobile.svg"):
            with self.subTest(name=name):
                root=ET.parse(ROOT/"assets"/name).getroot()
                self.assertTrue(root.tag.endswith("svg"))
                parts=root.attrib.get("viewBox","").replace(","," ").split()
                self.assertEqual(len(parts),4)
                x,y,width,height=map(float,parts)
                self.assertGreaterEqual(width,1)
                self.assertGreaterEqual(height,1)
                self.assertTrue(all(map(lambda v: abs(v)<1e7,(x,y,width,height))))
    def test_svg_files_are_not_empty(self):
        for name in ("profile-banner.svg","profile-banner-mobile.svg"):
            self.assertGreater((ROOT/"assets"/name).stat().st_size,100)

if __name__ == "__main__": unittest.main()