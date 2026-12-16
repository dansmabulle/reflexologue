"""Tests sans bibliothèque externe : python -m unittest discover -s tests"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted((ROOT / "src" / "pages").glob("*.html"))


class SiteStructureTests(unittest.TestCase):
    def test_all_pages_have_shared_components(self):
        self.assertEqual(len(PAGES), 11)
        for page in PAGES:
            with self.subTest(page=page.name):
                output = (ROOT / page.name).read_text(encoding="utf-8")
                self.assertEqual(output.count('class="site-header"'), 1)
                self.assertEqual(output.count('class="site-footer"'), 1)
                self.assertEqual(output.count('class="rdv-button-fixed"'), 1)
                self.assertEqual(len(re.findall(r'<main\b', output)), 1)
                self.assertEqual(len(re.findall(r'</main>', output)), 1)
                self.assertEqual(output.count('aria-current="page"'), 1)
                self.assertEqual(len(re.findall(r'<link rel="canonical"', output)), 1)
                self.assertEqual(len(re.findall(r'<meta name="viewport"', output)), 1)
                self.assertNotIn('<!-- @include', output)
                self.assertIn(f'href="{page.name}" class="active" aria-current="page"', output)

    def test_local_assets_exist(self):
        for page in PAGES:
            output = (ROOT / page.name).read_text(encoding="utf-8")
            for path in re.findall(r'\b(?:src|href)="(asset/[^\"]+)"', output):
                with self.subTest(page=page.name, asset=path):
                    self.assertTrue((ROOT / path).is_file())

    def test_all_pages_have_same_menu(self):
        header = (ROOT / "src/partials/header.html").read_text(encoding="utf-8")
        links = re.findall(r'<a href="([^\"]+\.html)"', header)
        self.assertEqual(len(links), 11)
        self.assertEqual(set(links), {page.name for page in PAGES})

    def test_faq_is_accessible_without_hover(self):
        faq = (ROOT / "faq.html").read_text(encoding="utf-8")
        self.assertEqual(faq.count('<details class="faq-question">'), 4)
        self.assertEqual(faq.count('<summary>'), 4)


if __name__ == "__main__":
    unittest.main()
