"""Build the city from GitHub's signed-out contribution calendar."""
import re
import sys
import os
import tempfile
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

if __package__:
    from .city import render
else:
    from city import render

USER = "parsampnami"
URL = f"https://github.com/users/{USER}/contributions"
OUTPUT = Path(__file__).resolve().parents[1] / "assets/analytics"
DAYS = 360


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.account = False
        self.days = {}
        self.labels = {}
        self.active = None

    def handle_starttag(self, tag, attrs):
        info = dict(attrs)
        if info.get("data-graph-url") == f"/users/{USER}/contributions":
            self.account = True
        if tag == "td" and "data-date" in info:
            key = info.get("id", "")
            if not key.startswith("contribution-day-component-") or key in self.days:
                raise ValueError("Invalid calendar cell")
            self.days[key] = date.fromisoformat(info["data-date"])
        if tag == "tool-tip" and info.get("for", "").startswith("contribution-day-component-"):
            self.active = info["for"]
            if self.active in self.labels:
                raise ValueError("Duplicate label")
            self.labels[self.active] = ""

    def handle_data(self, data):
        if self.active:
            self.labels[self.active] += data

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.active = None

    def completed(self, today):
        if not self.account or self.days.keys() != self.labels.keys():
            raise ValueError("Wrong account or incomplete response")
        counts = {}
        for key, day in self.days.items():
            label = self.labels[key].strip()
            match = re.fullmatch(r"(No|[0-9][0-9,]*) contributions? on (.+?)\.?", label)
            if not match or day in counts or day > today:
                raise ValueError("Invalid contribution data")
            stamp = re.sub(r"(?<=\d)(st|nd|rd|th)\b", "", match[2])
            if stamp not in (f"{day:%B} {day.day}", f"{day:%B} {day.day}, {day.year}"):
                raise ValueError("Unexpected calendar label")
            counts[day] = 0 if match[1] == "No" else int(match[1].replace(",", ""))
        first = today - timedelta(days=DAYS)
        if not all(first + timedelta(days=i) in counts for i in range(DAYS)):
            raise ValueError("Missing or stale calendar days")
        return {day: counts[day] for day in sorted(counts) if first <= day < today}


def fetch():
    request = Request(URL, headers={"User-Agent": "novo-obsidian-public-calendar",
                                    "Accept-Language": "en-US", "Accept": "text/html"})
    with urlopen(request, timeout=25) as response:
        if response.status != 200 or response.url != URL:
            raise ValueError("Unexpected calendar response")
        calendar = Calendar()
        calendar.feed(response.read(3_000_000).decode("utf-8"))
        calendar.close()
        return calendar


def ledger(days, today):
    first, last = min(days), max(days)
    rows = [
        "# GitHub activity · Contribution City", "",
        f"[Public calendar](https://github.com/{USER}) · {first} to {last} · Last refreshed {today} UTC",
        "",
        "Each tile represents one calendar date. Each contribution adds the same height. "
        "Flat tiles represent zero. Cyan glass marks days with six or more contributions. "
        "The first date starts at the left corner. Read 24 days diagonally up to the right, "
        "then start the next row one tile down and right. The last day sits at the right corner.",
        "",
        "These are the counts GitHub shows signed out, including anonymized activity if enabled. "
        "Dates follow GitHub's calendar. The current UTC day is excluded. "
        "If the image fails, use the daily values below or visit the profile for newer activity.",
        "", "| Date | Contributions |", "| --- | ---: |",
    ]
    rows.extend(f"| {day} | {count} |" for day, count in days.items())
    return ("\n".join(rows) + "\n").encode()


def refresh():
    calendar = fetch()
    today = datetime.now(timezone.utc).date()
    days = calendar.completed(today)
    files = {"city.png": render(list(days.values())), "calendar.md": ledger(days, today)}
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT) as folder:
        for name, data in files.items():
            (Path(folder) / name).write_bytes(data)
        for name in files:
            os.replace(Path(folder) / name, OUTPUT / name)


if __name__ == "__main__":
    try:
        refresh()
    except (OSError, ValueError):
        sys.exit("Calendar unavailable, invalid or rate limited. Retain the previous city and retry later.")
