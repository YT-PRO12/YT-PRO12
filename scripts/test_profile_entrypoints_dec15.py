"""Check public profile navigation without exposing private project links."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ProfileEntrypointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_public_recruiter_links_are_present(self):
        for url in (
            "https://yatharth-engineering-portfolio.vercel.app/resume/Yatharth_Goyal_Resume.pdf",
            "https://yatharth-engineering-portfolio.vercel.app/",
            "https://github.com/YT-PRO12/AegisED",
            "https://github.com/YT-PRO12/EduPredictAI",
        ):
            with self.subTest(url=url):
                self.assertIn(url, self.readme)

    def test_private_evalforge_project_is_not_linked_as_public_source(self):
        self.assertIn("EvalForge", self.readme)
        self.assertIn("private repository", self.readme)
        self.assertNotIn("https://github.com/YT-PRO12/EvalForge", self.readme)

    def test_banner_has_alt_text_and_navigation_targets(self):
        self.assertIn('alt="Yatharth Goyal', self.readme)
        self.assertIn('href="#selected-projects"', self.readme)
        self.assertIn('href="#engineering-toolkit"', self.readme)

if __name__ == "__main__":
    unittest.main()