from html import escape
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from PIL import Image
from scripts import profile
from scripts.validate_product_assets import check, inspect_cover, DIMENSIONS


class ProductContract(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.items = profile.catalog()
        self.artwork = self.root / "assets/products"
        shutil.copytree(profile.PRODUCTS, self.artwork)
        (self.root / "README.md").write_text(profile.compose(), encoding="utf-8")
        self.target = self.artwork / self.items[0]["id"] / "cover.webp"

    def test_owner_overwrite_does_not_change_markup(self):
        self.assertEqual(len(check(self.root)), 14)
        before = profile.compose()
        for filename, size in DIMENSIONS.items():
            path = self.target.with_name(filename)
            Image.new("RGB", size, "#111827").save(path, "WEBP")
        self.assertEqual(len(check(self.root)), 12)
        self.assertEqual(profile.compose(), before)

    def test_broken_files_do_not_get_rewritten(self):
        scenarios = [b"", b"invalid", b"RIFF" + b"\x00" * 4 + b"WEBP", b"X" * 1_000_001]
        for content in scenarios:
            with self.subTest(length=len(content)), self.assertRaises(ValueError):
                self.target.write_bytes(content)
                inspect_cover(self.target, DIMENSIONS[self.target.name])
            self.assertEqual(self.target.read_bytes(), content)
        for size in [(1200, 360), (1200, 600)]:
            Image.new("RGB", size).save(self.target, "WEBP")
            with self.assertRaisesRegex(ValueError, "2400x720"):
                check(self.root)
        Image.new("RGB", (2400, 720)).save(self.target, "JPEG")
        with self.assertRaisesRegex(ValueError, "WebP"):
            check(self.root)

    def test_missing_and_misnamed(self):
        self.target.rename(self.target.with_name("cover-v2.webp"))
        with self.assertRaisesRegex(ValueError, "unexpected name"):
            check(self.root)
        self.target.with_name("cover-v2.webp").unlink()
        with self.assertRaisesRegex(ValueError, "missing"):
            check(self.root)

    def test_catalog_is_ordered_unlinked_and_accessible(self):
        source = profile.compose()
        for item in self.items:
            art = profile.product_card(item)
            self.assertNotIn("href=", art)
            self.assertIn(escape(item["subtitle"]), art)
            self.assertIn(f'/{item["id"]}/cover-mobile.webp', art)
            self.assertIn(f'/{item["id"]}/cover.webp', art)
        readme = self.root / "README.md"
        readme.write_text(source.replace("cover.webp", "cover-old.webp", 1), encoding="utf8")
        with self.assertRaisesRegex(ValueError, "README"):
            check(self.root)

    def test_no_private_destinations_or_duplicate_slugs(self):
        with patch.object(profile, "PRODUCTS", self.artwork):
            for attrs in [{"url": "https://example.com"}, {"id": "../demo"},
                          {"id": self.items[1]["id"]}, {"subtitle": "https://example.com"}]:
                trial = [self.items[0] | attrs, *self.items[1:]]
                (self.artwork / "catalog.json").write_text(json.dumps(trial), encoding="utf8")
                with self.assertRaises(ValueError):
                    profile.catalog()

    def test_release_refuses_default_plates(self):
        folder = self.root / "docs"
        folder.mkdir()
        (folder / "PRODUCT_ASSET_REGISTER.md").write_text("", encoding="utf8")
        with self.assertRaisesRegex(ValueError, "PLACEHOLDER"):
            check(self.root, release=True)
