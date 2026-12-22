"""Clicks through the review app against a fake CRM. Needs Flask: .venv/bin/python -m unittest discover tests"""
import os
import sys
import tempfile
import unittest

sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.path.dirname(os.path.abspath(__file__))]
import state
from app import create_app
from fake_crm import FakeCRM
from match import match
from test_match import ELM, PARENTS, account


class ReviewApp(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "state.db")
        # One safe change (a zip typo) and one that needs judgment (off the website).
        self.crm = FakeCRM(PARENTS + [account("a", zip="11112"), account("d", "Bellhaven of Bay", street="5 Lake Rd", city="Bay")])
        self.web = create_app(self.path, self.crm).test_client()

    def propose(self):
        db = state.connect(self.path)
        counts = state.save(db, match([ELM], self.crm.get_all("accounts"), []))
        db.close()
        return counts

    def proposals(self):
        db = state.connect(self.path)
        rows = {p["kind"]: p for p in state.load(db)}
        db.close()
        return rows

    def page(self, url="/"):
        return self.web.get(url).get_data(as_text=True)

    def decide(self, kind, status, **form):
        return self.web.post("/decide/" + self.proposals()[kind]["key"], data={"status": status, **form})

    def test_empty_queue_says_what_to_do(self):
        self.assertIn("python3 pipeline.py", self.page())

    def test_full_flow(self):
        self.propose()
        self.assertIn("0 of 2 reviewed · 0 applied", self.page())
        self.assertLess(self.page().index("Bellhaven of Elm"), self.page().index("Bellhaven of Bay"))   # safe one first
        self.decide("Fix address", "approved")
        self.decide("Flag for review", "rejected", reason="Checking with ops")
        self.assertEqual(self.crm.writes, [])                                    # approving writes nothing
        self.assertIn("Apply 1 approved change<", self.page())
        self.assertIn("Checking with ops", self.page("/?status=rejected"))
        self.assertIn("1 of 1 changes applied", self.web.post("/apply", follow_redirects=True).get_data(as_text=True))
        self.assertEqual(self.crm.writes, [("update", "a", {"billing_zip": "11111"})])
        self.assertIn("2 of 2 reviewed · 1 applied", self.page())
        self.assertEqual(self.propose()["new"], 0)

    def test_approve_all_skips_judgment_cases_and_asks_first(self):
        self.propose()
        self.assertNotIn("Bellhaven of Bay", self.page("/approve-high"))
        self.assertEqual({p["status"] for p in self.proposals().values()}, {"pending"})   # looking approves nothing
        self.web.post("/approve-high", data={"key": [p["key"] for p in self.proposals().values()]})
        self.assertEqual({k: p["status"] for k, p in self.proposals().items()}, {"Fix address": "approved", "Flag for review": "pending"})

    def test_undo_and_filters(self):
        self.propose()
        self.decide("Fix address", "approved")
        self.decide("Fix address", "pending")
        self.assertEqual(self.proposals()["Fix address"]["status"], "pending")
        self.assertNotIn("<h2>Bellhaven of Elm", self.page("/?q=bay"))
        self.assertIn("Nothing matches", self.page("/?confidence=Low"))

    def test_enter_in_the_reason_box_does_not_approve(self):
        self.propose()
        form = self.page().split('class="decide"')[1]
        self.assertLess(form.index("<button disabled hidden>"), form.index('value="approved"'))

    def test_other_websites_cannot_press_buttons(self):
        self.propose()
        self.assertEqual(self.web.post("/apply", headers={"Origin": "https://evil.example"}).status_code, 403)
        self.assertEqual(self.web.get("/", headers={"Host": "evil.example"}).status_code, 403)


if __name__ == "__main__":
    unittest.main()
