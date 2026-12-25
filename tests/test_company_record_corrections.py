"""Corrected funding figures cite the page that states them and keep the older record."""
import html
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import static_pages as sp


class CompanyRecordCorrectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        load = lambda name: json.loads((ROOT / "data" / name).read_text())
        cls.data, cls.health = load("canonical.json"), load("business-health.json")
        cls.profiles = {row["company_id"]: row for row in load("profile-content.json")["entries"]}
        cls.research = sp.Research(cls.data)

    def headline(self, cid):
        figures = sp.key_figures(self.research, cid, self.profiles.get(cid))
        return sp.company_headline_facts(self.research, self.research.companies[cid], figures, self.profiles.get(cid), self.health)

    def rows(self, cid):
        figures = sp.key_figures(self.research, cid, self.profiles.get(cid))
        page = sp.figures_html(self.research, self.research.companies[cid], figures, [], [], self.profiles.get(cid),
                               finance=self.health["profile_finance"].get(cid), health=self.health)
        return {re.search(r'data-metric="([^"]+)"', row).group(1): row for row in re.findall(r"<tr\b.*?</tr>", page, re.S) if "data-metric" in row}

    def test_terac_shows_the_total_on_its_about_page_and_keeps_the_earlier_one(self):
        page = html.unescape(self.headline("terac"))
        for text in ("$16M", "Source checked 25 Dec 2026", "Company-reported", "The page gives no date for the total.",
                     "No confirmed revenue figure", 'href="https://terac.com/about"'):
            self.assertIn(text, page)
        self.assertNotIn("$9M", page)
        earlier = html.unescape(self.rows("terac")["terac.claim.total_funding.metric-0"])
        self.assertIn("$9M", earlier)
        self.assertIn("On 12 Oct 2026 the post cited here gave $9M. The same post and Terac’s About page now say $16M.", earlier)
        current = self.profiles["terac"]["current_facts"]
        self.assertEqual((current["reviewed_on"], current["rows"][0]["value"]), ("2026-12-25", "$16 million · company-reported"))
        self.assertEqual([source["published_on"] for source in current["sources"]], [None, "2026-06-18"])

    def test_prime_intellect_valuation_leads_with_the_source_that_states_it(self):
        page = html.unescape(self.headline("prime_intellect"))
        valuation = page[page.index("$1B"):]
        self.assertIn("https://www.cooley.com/news/coverage/2026/", valuation)
        self.assertIn("Cooley, counsel to Prime Intellect", valuation)
        self.assertIn("Prime Intellect’s own post gives no valuation.", valuation)
        self.assertNotIn("primeintellect.ai", valuation)
        row = self.rows("prime_intellect")["prime_intellect.claim.funding_rounds-2-valuation_usd.metric-0"]
        links = re.findall(r'href="(https://[^"]+)"', row)
        self.assertEqual([re.sub(r"^https://(www\.)?([^/]+)/.*", r"\2", url) for url in links], ["cooley.com", "primeintellect.ai"])

    def test_no_other_profile_changes_its_leading_source_or_revenue_statement(self):
        finance = self.health["profile_finance"]
        self.assertEqual([cid for cid, row in finance.items() if row.get("states_revenue_gap")], ["terac"])
        self.assertEqual([cid for cid, row in finance.items() if (row["headline"] or {}).get("leads_citation")], ["prime_intellect"])
        for cid in ("elorian", "benchflow", "polymath_ai_labs"):
            self.assertNotIn("No confirmed revenue figure", self.headline(cid), cid)


if __name__ == "__main__":
    unittest.main()
