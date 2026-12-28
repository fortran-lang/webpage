"""Check the English Learn card and the outline it opens after a site build."""

import unittest
from pathlib import Path

from bs4 import BeautifulSoup


class LegacyGuideTest(unittest.TestCase):
    def test_card_opens_complete_guide(self):
        learn = Path(__file__).resolve().parents[1] / "build/html/learn"
        index = BeautifulSoup((learn / "index.html").read_text(), "html.parser")
        card = index.select_one(".sd-card a[href='../learn/legacy/']")
        self.assertIsNotNone(card)
        self.assertEqual(card.get_text(strip=True), "Legacy Fortran code")
        guide = learn / card["href"] / "index.html"
        page = BeautifulSoup(guide.read_text(), "html.parser")
        for permalink in page.select("h2 .headerlink"):
            permalink.decompose()
        self.assertEqual(
            [heading.get_text(strip=True) for heading in page.select("article h2")],
            [
                "Compile the original program",
                "Build with f2c when a Fortran compiler is unavailable",
                "Declare variables before making other edits",
                "Analyze and refactor the code",
                "Find experienced help",
                "Call Fortran from Python",
                "Call Fortran from C and C++",
                "Evaluate source-to-source translators",
            ],
        )


if __name__ == "__main__":
    unittest.main()
