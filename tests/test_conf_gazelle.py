import os
import sys
import unittest

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CLASSIC_PKG_DIR = os.path.join(ROOT_DIR, "packages", "arrera-gazelle")
MODERN_PKG_DIR = os.path.join(ROOT_DIR, "packages", "arrera-gazelle-modern")

for p in (CLASSIC_PKG_DIR, MODERN_PKG_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)

from arrera_gazelle import arrera_gazelle, confGazelle as ClassicConfGazelle
from arrera_gazelle_modern import arrera_gazelle_modern, confGazelle as ModernConfGazelle


class TestConfGazelle(unittest.TestCase):
    def test_classic_defaults(self):
        cfg = ClassicConfGazelle()
        self.assertEqual(cfg.iconSoft, "")
        self.assertTrue(cfg.github_integration)
        self.assertTrue(cfg.micro_use)
        self.assertEqual(cfg.listGenre, ["monsieur", "madame", "maitre"])
        self.assertIn("google", cfg.listMoteurRecherche)

    def test_modern_defaults(self):
        cfg = ModernConfGazelle()
        self.assertEqual(cfg.iconSoft, "")
        self.assertTrue(cfg.github_integration)
        self.assertTrue(cfg.micro_use)
        self.assertEqual(cfg.listGenre, ["monsieur", "madame", "maitre"])
        self.assertIn("duckduckgo", cfg.listMoteurRecherche)

    def test_default_lists_are_not_shared_across_instances(self):
        c1 = ClassicConfGazelle()
        c2 = ClassicConfGazelle()
        c1.listGenre.append("docteur")
        self.assertNotIn("docteur", c2.listGenre)

    def test_custom_values(self):
        cfg = ModernConfGazelle(
            iconSoft="asset/logo-six.png",
            github_integration=False,
            micro_use=False,
            listGenre=["madame"],
            listMoteurRecherche=["qwant"],
        )
        self.assertEqual(cfg.iconSoft, "asset/logo-six.png")
        self.assertFalse(cfg.github_integration)
        self.assertFalse(cfg.micro_use)
        self.assertEqual(cfg.listGenre, ["madame"])
        self.assertEqual(cfg.listMoteurRecherche, ["qwant"])

    def test_packages_export_expected_classes(self):
        self.assertEqual(arrera_gazelle.__name__, "arrera_gazelle")
        self.assertEqual(arrera_gazelle_modern.__name__, "arrera_gazelle_modern")


if __name__ == "__main__":
    unittest.main()
