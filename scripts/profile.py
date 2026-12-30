"""Compose the profile. Replacing cover art never requires running this file."""
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRODUCTS = ROOT / "assets/products"
COMPANY = "https://novoteam.ir/"
PROFILE = "https://github.com/parsampnami"
NARROW = "(max-width: 1011px)"
MOTION = "(prefers-reduced-motion: no-preference)"


def picture(folder, alt, link=None, motion=True, extension="jpg"):
    parts = ["<picture>"]
    if motion:
        parts.append(f'<source media="{NARROW} and {MOTION}" srcset="{folder}/compact.webp">')
    parts.append(f'<source media="{NARROW}" srcset="{folder}/compact.{extension}">')
    if motion:
        parts.append(f'<source media="{MOTION}" srcset="{folder}/wide.webp">')
    parts.append(f'<img width="100%" src="{folder}/wide.{extension}" alt="{escape(alt)}"></picture>')
    tag = "".join(parts)
    return f'<a href="{escape(link)}">\n{tag}\n</a>' if link else tag


def catalog():
    items = json.loads((PRODUCTS / "catalog.json").read_text(encoding="utf-8"))
    if not isinstance(items, list) or len(items) != 7:
        raise ValueError("Expected the seven requested products")
    seen = set()
    for item in items:
        if set(item) != {"id", "name", "subtitle"}:
            raise ValueError("Product cards accept only an ID, name and subtitle")
        key = item["id"]
        if not re.fullmatch("[a-z0-9-]+", key) or key in seen:
            raise ValueError("Duplicate or invalid product ID")
        for field in ("name", "subtitle"):
            if not item[field].strip() or re.search(r'[<>\[\]\r\n]|://', item[field]):
                raise ValueError(f"Check the plain text for {key}")
        seen.add(key)
    return items


def product_card(item):
    folder = f"assets/products/{item['id']}"
    alt = escape(f"{item['name']} · {item['subtitle']}")
    return (f'<picture><source media="{NARROW}" srcset="{folder}/cover-mobile.webp">'
            f'<img width="100%" src="{folder}/cover.webp" alt="{alt}"></picture>')


def compose():
    items = catalog()
    parts = [
        picture("assets/hero", "Parsa Mohammadpour Nami — Founder & CEO at NOVO. Software Engineering · AI · Distributed Systems. Engineering intelligence. Building the future."),
        picture("assets/engineering", "Engineering focus · Artificial Intelligence, Distributed Systems, Backend Engineering, Infrastructure & DevOps"),
        picture("assets/novo", "NOVO · Engineering what’s next.", COMPANY),
        picture("assets/innovations", "Selected innovations", motion=False),
        *(product_card(item) for item in items),
        picture("assets/stack", "Technical stack · Python, Django, Django REST Framework, Docker, Git, React", motion=False, extension="svg"),
        '<a href="assets/analytics/calendar.md"><img width="100%" src="assets/analytics/city.png" alt="Contribution City · 360 completed days of public calendar activity. Building height is proportional to contributions. Open for dates and counts."></a>',
        picture("assets/footer", "PMN · Parsa Mohammadpour Nami · novoteam.ir", COMPANY, motion=False),
    ]
    links = [(COMPANY, "NOVO"), ("https://www.linkedin.com/in/parsa-pournami/", "LinkedIn"),
             (PROFILE + "?tab=repositories", "Repos"),
             ("assets/analytics/calendar.md", "Activity")]
    nav = " · ".join(f'<a href="{url}">{escape(label)}</a>' for url, label in links)
    catalog_text = "".join(f"- **{item['name']}** · {item['subtitle']}\n" for item in items)
    art = '\n'.join(parts).replace('<img width=', '<img align="middle" width=')
    return ('<p align="center">\n' + art + '\n</p>\n\n'
            + f'<p align="center">{nav}</p>\n\n'
            + '<details>\n<summary>Profile in plain text</summary>\n\n'
            + '**Parsa Mohammadpour Nami** · Founder & CEO at [NOVO](https://novoteam.ir/)\n\n'
            + 'Software engineer and BSc Computer Science student. I build backends with Python and Django. '
            + 'My interests include AI, distributed systems and infrastructure.\n\n'
            + 'I use Django REST Framework, React, Docker and Git.\n\n'
            + '**Selected innovations**\n\n' + catalog_text + '\n'
            + '[GitHub activity](assets/analytics/calendar.md) covers 360 completed days. '
            + 'Each tile is one day and each contribution adds the same height.\n\n'
            + '</details>\n')


if __name__ == "__main__":
    (ROOT / "README.md").write_text(compose(), encoding="utf-8", newline="\n")
