"""Read-only checks for the seven independent GitHub covers."""
import argparse
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import struct
import sys
import warnings

from PIL import Image, features

if __package__:
    from .profile import ROOT, NARROW, catalog
else:
    from profile import ROOT, NARROW, catalog

DIMENSIONS = {"cover.webp": (2400, 720), "cover-mobile.webp": (1200, 600)}
# Hashes distinguish the original review cards even when moved to another slot.
REVIEW_DIGESTS = Path(__file__).with_name("review_covers.txt")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CardMarkup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_link = False
        self.picture = None
        self.cards = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "a":
            self.in_link = True
        if tag == "picture":
            self.picture = []
        if tag in ("source", "img"):
            address = values.get("srcset") or values.get("src", "")
            if "products/" in address:
                if self.in_link or self.picture is None:
                    raise ValueError(f"{address}: expected a standalone, unlinked picture")
                self.picture.append((tag, address, values.get("media"), values.get("alt")))

    def handle_endtag(self, tag):
        if tag == "a":
            self.in_link = False
        if tag == "picture":
            if self.picture:
                self.cards.append(self.picture)
            self.picture = None


def inspect_cover(path, expected):
    size = path.stat().st_size
    if size > 1_000_000:
        raise ValueError(f"{size:,} bytes. Export below 1 MB, preferably below 500 KB.")
    with path.open("rb") as stream:
        header = stream.read(12)
    if header[:4] != b"RIFF" or header[8:] != b"WEBP" or int.from_bytes(header[4:8], "little") + 8 != size:
        raise ValueError("Invalid WebP container. Export a complete WebP file.")
    with warnings.catch_warnings():
        warnings.simplefilter("error", Image.DecompressionBombWarning)
        with Image.open(path) as image:
            if image.format != "WEBP":
                raise ValueError("Expected WebP. Renaming a JPEG is insufficient.")
            if image.size != expected:
                w, h = expected
                message = f"Found {image.width}x{image.height}. Export {w}x{h}."
                if image.width * h != image.height * w:
                    message += " Incorrect aspect ratio."
                raise ValueError(message)
            if image.n_frames != 1:
                raise ValueError("Motion needs a separate compatibility review. Supply a still WebP.")
            if image.info.get("exif") or image.info.get("xmp"):
                raise ValueError("Remove embedded EXIF and XMP before review.")
            if image.info.get("icc_profile"):
                from io import BytesIO
                from PIL import ImageCms
                profile = ImageCms.getOpenProfile(BytesIO(image.info["icc_profile"]))
                if "srgb" not in ImageCms.getProfileDescription(profile).lower():
                    raise ValueError("Convert the color space to sRGB.")
            image.load()


def check(root=ROOT, release=False):
    if not features.check("webp"):
        raise ValueError("Install Pillow with WebP support.")
    items = catalog()
    base = root / "assets/products"
    expected = []
    issues = []
    review = set(REVIEW_DIGESTS.read_text("ascii").split())
    if len(review) != 14:
        raise ValueError("Check the 14 baseline review fingerprints.")
    pending = []
    for item in items:
        directory = base / item["id"]
        folder = directory.relative_to(root).as_posix()
        expected.append([("source", folder + "/cover-mobile.webp", NARROW, None),
                         ("img", folder + "/cover.webp", None, f"{item['name']} · {item['subtitle']}")])
        if directory.is_symlink() or not directory.is_dir():
            issues.append(f"{folder}: missing folder or unsafe symlink")
            continue
        for extra in {file.name for file in directory.iterdir()} - set(DIMENSIONS):
            issues.append(f"{folder}/{extra}: unexpected name. Keep only cover.webp and cover-mobile.webp.")
        for filename, dimensions in DIMENSIONS.items():
            path = directory / filename
            target = f"{folder}/{filename}"
            if path.is_symlink() or not path.is_file():
                issues.append(f"{target}: missing. Restore the exact file.")
                continue
            try:
                inspect_cover(path, dimensions)
                if digest(path) in review:
                    pending.append(target)
            except (OSError, ValueError, SyntaxError, struct.error,
                    Image.DecompressionBombError, Image.DecompressionBombWarning) as exc:
                issues.append(f"{target}: {exc}")
    for extra in {p.name for p in base.iterdir()} - {"catalog.json", *(item["id"] for item in items)}:
        issues.append(f"Unexpected product path {extra}")
    reader = CardMarkup()
    reader.feed((root / "README.md").read_text("utf8"))
    reader.close()
    if reader.cards != expected:
        issues.append("README paths, order, subtitles or mobile media differ from the catalog. Restore README.md.")
    if release:
        issues.extend(f"{path}: PLACEHOLDER. Release requires final artwork." for path in pending)
        register = (root / "docs/PRODUCT_ASSET_REGISTER.md").read_text("utf8")
        rows = [line for line in register.splitlines() if line.startswith("| ") and "assets/products/" in line]
        reviewed = [row for row in rows if "PUBLICATION_READY" in row and "OWNER_APPROVED" in row]
        if (len(reviewed) != len(items)
                or any(f"assets/products/{item['id']}/cover.webp" not in row
                       or f"assets/products/{item['id']}/cover-mobile.webp" not in row
                       or item["name"] not in row for item, row in zip(items, reviewed))):
            issues.append("Publication blocked. Obtain documented owner approval of all seven cards and copy.")
    if issues:
        raise ValueError("\n".join(issues))
    return pending


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--release", action="store_true", help="Require final reviewed covers and editorial sign-off")
    options = cli.parse_args()
    try:
        remaining = check(release=options.release)
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(f"Product validation failed:\n{exc}")
    print(f"14 static WebP files and 7 responsive cards checked. {len(remaining)} review placeholders remain.")
