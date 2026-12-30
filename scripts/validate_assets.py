"""Offline release checks. Run with the same Pillow environment as the city."""
import re
import hashlib
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from PIL import Image, ImageChops, ImageStat

if __package__:
    from .profile import ROOT, compose
    from .validate_product_assets import check
else:
    from profile import ROOT, compose
    from validate_product_assets import check

ORIGINALS = {
    "assets/branding/parsa-founder-portrait.png": "cf42136b81deaea069fb527d8f0610f4557a7b884504a3a13e30a65c852a3633",
    "assets/branding/novo-official-logo.png": "32de0c821875944a72f2795630f0b70e68d8064d30dfaa473a73a5b281867d19",
}


class Markup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.used = set()

    def handle_starttag(self, name, attrs):
        values = dict(attrs)
        if name not in ("picture", "source", "img", "a", "p", "summary", "details"):
            raise ValueError(f"Unexpected HTML tag {name}")
        if name == "a":
            target = values["href"]
            if not target.startswith("https://") and target != "assets/analytics/calendar.md":
                raise ValueError("Unexpected link")
        if name == "img" and not values.get("alt", "").strip():
            raise ValueError("Missing alt text")
        if name in ("source", "img"):
            path = values.get("srcset") or values["src"]
            if not path.startswith("assets/") or ".." in path or not (ROOT / path).is_file():
                raise ValueError(f"Invalid asset path {path}")
            if (path.endswith(".webp") and not path.startswith("assets/products/")
                    and "prefers-reduced-motion: no-preference" not in values.get("media", "")):
                raise ValueError("Missing motion gate")
            self.used.add(path)


def inspect_svg(file):
    root = ET.parse(file).getroot()
    ns = "{http://www.w3.org/2000/svg}"
    if root.tag != ns + "svg" or not root.findtext(ns + "title"):
        raise ValueError(f"Missing title {file}")
    for node in root.iter():
        if node.tag.removeprefix(ns) not in {
            "svg", "path", "g", "circle", "defs", "linearGradient", "stop",
            "title", "polygon", "polyline", "rect"
        }:
            raise ValueError(f"Unexpected SVG content {file}")
        for key, value in node.attrib.items():
            if key.startswith("on") or key.endswith("href") or key == "style":
                raise ValueError(f"Unexpected SVG attribute {file}")
            if "url(" in value and not re.fullmatch(r"url\(#[\w-]+\)", value):
                raise ValueError("Nonlocal SVG paint")


def inspect_bitmap(path):
    with Image.open(path) as image:
        if path.suffix == ".webp":
            if image.n_frames < 2 or image.info.get("loop") != 0:
                raise ValueError("Expected looping motion")
            with Image.open(path.with_suffix(".jpg")) as poster:
                if image.size != poster.size:
                    raise ValueError("Poster dimensions do not match")
                if path.parent.name == "engineering":
                    # Check all four scenes independently. A misplaced displacement map
                    # once erased most of the backend layers in motion only.
                    w, h = image.size
                    for j in range(4):
                        if path.stem == "wide":
                            x, y = (j % 2) * w // 2, (j // 2) * h // 2
                            box = (x + w // 4, y, x + w // 2, y + h // 2)
                        else:
                            box = (w // 2, 36 + j * 126, w, 36 + (j + 1) * 126)
                        def luminance(frame):
                            return ImageStat.Stat(frame.crop(box).convert("L")).mean[0]
                        if luminance(image) < .8 * luminance(poster):
                            raise ValueError(f"Missing engineering artwork in {path}, scene {j+1}")
            first = image.convert("RGB")
            total = 0
            changed = False
            for i in range(image.n_frames):
                image.seek(i)
                image.load()
                total += image.info["duration"]
                if i == image.n_frames // 2:
                    changed = ImageChops.difference(first, image.convert("RGB")).getbbox() is not None
            if not changed or not 6000 <= total <= 12000:
                raise ValueError(f"Invalid loop in {path}")
        else:
            image.verify()


def validate():
    check()
    for source, expected in ORIGINALS.items():
        if hashlib.sha256((ROOT / source).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Original branding file changed: {source}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if readme != compose():
        raise ValueError("README drift. Review the content then run python scripts/profile.py")
    tags = Markup()
    tags.feed(readme)
    tags.close()
    files = set()
    for path in (ROOT / "assets").rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT).as_posix()
        if path.is_symlink():
            raise ValueError("Symlinks are not allowed in profile artwork")
        if rel in ("assets/products/catalog.json", "assets/analytics/calendar.md"):
            continue
        if path.suffix not in (".jpg", ".svg", ".webp", ".png"):
            raise ValueError(f"Unexpected file {path}")
        files.add(rel)
        if path.suffix == ".svg":
            inspect_svg(path)
        elif not rel.startswith("assets/products/"):
            inspect_bitmap(path)
    if files - tags.used != set(ORIGINALS) | {"assets/identity/precision.jpg", "assets/identity/precision.webp"}:
        raise ValueError(f"Unexpected standalone or unapproved files {files - tags.used}")
    ledger = (ROOT / "assets/analytics/calendar.md").read_text("utf-8")
    rows = re.findall(r"^\| (\d{4}-\d\d-\d\d) \| (\d+) \|$", ledger, re.M)
    if len(rows) != 360:
        raise ValueError("Expected 360 public contribution dates")
    days = [date.fromisoformat(day) for day, count in rows]
    if days != [days[0]+timedelta(days=i) for i in range(360)]:
        raise ValueError("Dates must be consecutive")
    if f"{days[0]} to {days[-1]} · Last refreshed {days[-1]+timedelta(days=1)} UTC" not in ledger:
        raise ValueError("Check snapshot dates")
    print(f"{len(files)} independent images checked. Calendar, links and README match.")


if __name__ == "__main__":
    validate()
