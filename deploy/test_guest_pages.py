import re
import tempfile
import unittest
from pathlib import Path

from deploy import guest_pages


class GuestPages(unittest.TestCase):
    def test_public_projection(self):
        index = (guest_pages.HERE / "guest.html").read_text()
        with tempfile.TemporaryDirectory() as tmp:
            guest_pages.build(guest_pages.HERE.parent, Path(tmp))
            pages = {p.stem: p.read_text() for p in Path(tmp).glob("*.html")}
        self.assertEqual(len(pages), 20)
        self.assertCountEqual(re.findall(r'href="/guest/([NM]\d+)"', index), pages.keys())
        for code, page in pages.items():
            self.assertIn(f'href="/guest#{code}"', page)
            dates = re.findall(r"<time>(.*?)</time>", page)
            self.assertTrue(dates)
            self.assertEqual(dates, sorted(dates, reverse=True))
            self.assertNotRegex(page, r"AGT-|NSD-TCK-104264|EXC-3301154|<script|<form")
        self.assertEqual(sum("None recorded</dd><dt>Ticket status" in p for p in pages.values()), 7)
        self.assertEqual(sum(p.count("min active") for p in pages.values()), 25)
        self.assertIn("No linked ticket", pages["N03"])
        self.assertIn("Pending Carrier", pages["N08"])
        self.assertIn("Store transfer", pages["M05"])
        self.assertIn("Recorded action</dt><dd>Unknown", pages["M03"])
        self.assertIn("Recorded action</dt><dd>No action", pages["M04"])
