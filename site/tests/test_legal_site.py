from pathlib import Path
import unittest


SITE_DIR = Path(__file__).resolve().parents[1]
HTML_FILES = [
    SITE_DIR / "index.html",
    SITE_DIR / "privacy.html",
    SITE_DIR / "terms.html",
]
EXPECTED_EMAIL = "admin.finalwhistle@gmail.com"


class LegalSiteTests(unittest.TestCase):
    def test_no_email_placeholders_remain(self) -> None:
        for html_file in HTML_FILES:
            with self.subTest(file=html_file.name):
                content = html_file.read_text(encoding="utf-8")
                self.assertNotIn("[REEMPLAZAR_EMAIL_LEGAL]", content)

    def test_contact_email_is_present_in_legal_pages(self) -> None:
        for html_file in HTML_FILES:
            with self.subTest(file=html_file.name):
                content = html_file.read_text(encoding="utf-8")
                self.assertIn(EXPECTED_EMAIL, content)

    def test_pages_link_to_each_other(self) -> None:
        index_content = (SITE_DIR / "index.html").read_text(encoding="utf-8")
        privacy_content = (SITE_DIR / "privacy.html").read_text(encoding="utf-8")
        terms_content = (SITE_DIR / "terms.html").read_text(encoding="utf-8")

        self.assertIn('./privacy.html', index_content)
        self.assertIn('./terms.html', index_content)
        self.assertIn('./index.html', privacy_content)
        self.assertIn('./terms.html', privacy_content)
        self.assertIn('./index.html', terms_content)
        self.assertIn('./privacy.html', terms_content)

    def test_public_site_does_not_expose_internal_repo_or_build_details(self) -> None:
        forbidden_strings = (
            '`docs/`',
            'documentación interna del repo',
            'PRIVACY_POLICY_URL',
            'GitHub Pages',
            'artefacto independiente',
        )

        for html_file in HTML_FILES:
            with self.subTest(file=html_file.name):
                content = html_file.read_text(encoding="utf-8")
                for forbidden in forbidden_strings:
                    self.assertNotIn(forbidden, content)


if __name__ == "__main__":
    unittest.main()
