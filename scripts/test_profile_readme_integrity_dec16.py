"""Run the repository-local profile checks as an offline regression."""
import unittest

from check_profile_readme import main as check_profile_readme


class ProfileReadmeIntegrityTests(unittest.TestCase):
    def test_profile_links_sections_and_navigation_remain_valid(self):
        check_profile_readme()

if __name__ == "__main__":
    unittest.main()