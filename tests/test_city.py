from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from scripts import generate_stats as stats
from scripts.city import render


def sample(today, length=360):
    calendar = stats.Calendar()
    calendar.feed(f'<div data-graph-url="/users/{stats.USER}/contributions"></div>')
    for i in range(length):
        day = today - timedelta(days=i+1)
        ident = f"contribution-day-component-{i}"
        count = "No contributions" if i else "1 contribution"
        calendar.feed(f'<td data-date="{day}" id="{ident}"></td>'
                      f'<tool-tip for="{ident}">{count} on {day:%B} {day.day}.</tool-tip>')
    return calendar


class CityTests(unittest.TestCase):
    def test_calendar_order_and_boundary(self):
        today = date(2026, 3, 10)
        values = sample(today, 365).completed(today)
        self.assertEqual(len(values), 360)
        self.assertEqual(min(values), today - timedelta(days=360))
        self.assertEqual(max(values), today - timedelta(days=1))
        self.assertEqual(list(values.values()), [0] * 359 + [1])
        self.assertIn(b"2026-03-09 | 1", stats.ledger(values, today))

    def test_reject_incomplete_or_wrong_data(self):
        today = date(2026, 3, 10)
        for error in ("missing", "amount", "account", "date", "stale"):
            with self.subTest(error=error), self.assertRaises(ValueError):
                calendar = sample(today, 359 if error == "missing" else 360)
                key = next(iter(calendar.days))
                if error == "account":
                    calendar.account = False
                if error == "amount":
                    calendar.labels[key] = "unknown contribution on March 9."
                if error == "date":
                    calendar.days[key] = today
                calendar.completed(today + timedelta(days=int(error == "stale")))

    def test_network_failure_keeps_last_render(self):
        with TemporaryDirectory() as folder:
            out = Path(folder)
            old = {"city.png": b"prior image", "calendar.md": b"prior ledger"}
            for file, data in old.items():
                (out / file).write_bytes(data)
            with patch.object(stats, "OUTPUT", out), patch.object(stats, "fetch") as fetch:
                for code in (403, 429):
                    fetch.side_effect = HTTPError(stats.URL, code, "", {}, None)
                    with self.assertRaises(HTTPError) as caught:
                        stats.refresh()
                    caught.exception.close()
                self.assertEqual({name: (out / name).read_bytes() for name in old}, old)

    def test_determinism_and_empty_calendar(self):
        for invalid in ([0], [False] * 360, [-1] * 360):
            with self.assertRaises(ValueError):
                render(invalid)
        blank = render([0] * 360)
        self.assertEqual(blank, render([0] * 360))
        self.assertNotEqual(blank, render([0] * 359 + [5]))
