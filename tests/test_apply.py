"""Tests applying approved changes against a fake CRM."""
import json
import os
import sys
import unittest

sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.path.dirname(os.path.abspath(__file__))]
import state
from apply import apply_approved
from fake_crm import FakeCRM
from match import match
from test_match import ELM, PARENTS, account

GONE = dict(street="5 Lake Rd", city="Bay", zip="33333")


class Apply(unittest.TestCase):
    def start(self, *accounts, sites=(ELM,), approve=True):
        self.sites, self.db = list(sites), state.connect(":memory:")
        self.crm = FakeCRM(PARENTS + list(accounts))
        self.propose()
        if approve:
            for p in state.load(self.db):
                state.decide(self.db, p["key"], "approved")

    def propose(self):
        return state.save(self.db, match(self.sites, self.crm.get_all("accounts"), self.crm.get_all("contacts")))

    def apply(self):
        return [r["status"] for r in apply_approved(self.db, self.crm)]

    def result(self):
        return state.load(self.db)[0]["result"]

    def test_only_approved_changes_write(self):
        self.start(account("a", parent="HV"), approve=False)
        self.assertEqual((self.apply(), self.crm.writes), ([], []))
        state.decide(self.db, state.load(self.db)[0]["key"], "rejected")
        self.assertEqual((self.apply(), self.crm.writes), ([], []))

    def test_direct_move(self):
        self.start(account("a", parent="HV", lifetime_revenue=100))
        self.assertEqual(self.apply(), ["applied"])
        self.assertEqual(self.crm.writes, [("update", "a", {"parent_id": "BH"})])
        self.assertEqual((self.apply(), len(self.crm.writes)), ([], 1))   # pressing Apply again does nothing

    def test_ar_that_appears_after_review_stops_the_move(self):
        self.start(account("a", parent="HV", lifetime_revenue=100))
        self.crm.accounts["a"]["outstanding_ar"] = 50
        self.assertEqual((self.apply(), self.crm.writes), (["approved"], []))
        self.assertIn("SOP", self.result())

    def test_blank_billing_stops_the_move(self):
        self.start(account("a", parent="HV"))
        self.crm.accounts["a"]["outstanding_ar"] = None
        self.assertEqual((self.apply(), self.crm.writes), (["approved"], []))

    def sop_case(self):
        self.old = account("a", parent="CT", lifetime_revenue=100, outstanding_ar=50)
        self.start(self.old)

    def test_sop_creates_then_links_and_changes_nothing_else(self):
        self.sop_case()
        self.assertEqual(self.apply(), ["applied"])
        self.assertEqual([w[0] for w in self.crm.writes], ["create", "update"])
        new_id = self.crm.writes[0][1]
        self.assertEqual(self.crm.accounts["a"], {**self.old, "chow_current_account": new_id})
        self.assertEqual(self.crm.accounts[new_id]["parent_id"], "BH")

    def test_ar_paid_after_review_stops_the_sop_before_creating(self):
        self.sop_case()
        self.crm.accounts["a"]["outstanding_ar"] = 0
        self.assertEqual((self.apply(), self.crm.writes), (["approved"], []))

    def test_retry_after_failed_link_does_not_create_twice(self):
        self.sop_case()
        real = self.crm.update_account

        def broken(*args):
            raise RuntimeError("link failed")
        self.crm.update_account = broken
        self.assertEqual(self.apply(), ["approved"])
        key = state.load(self.db)[0]["key"]
        self.assertFalse(state.decide(self.db, key, "pending"))   # half done, so it can't be undone
        self.crm.update_account = real
        self.assertEqual(self.apply(), ["applied"])
        self.assertEqual([w[0] for w in self.crm.writes], ["create", "update"])

    def test_retry_after_lost_reply_does_not_create_twice(self):
        self.sop_case()
        self.crm.fail_next = "lose reply"
        self.assertEqual(self.apply(), ["approved"])
        self.assertEqual(self.apply(), ["applied"])
        self.assertEqual([w[0] for w in self.crm.writes], ["create", "update"])

    def test_change_made_by_someone_else_is_not_overwritten(self):
        self.start(account("a", "Old Manor"))
        self.crm.accounts["a"]["name"] = "Edited by a rep"
        self.assertEqual((self.apply(), self.crm.writes), (["approved"], []))

    def test_already_correct_counts_as_applied_without_writing(self):
        self.start(account("a", parent="HV"))
        self.crm.accounts["a"]["parent_id"] = "BH"
        self.assertEqual((self.apply(), self.crm.writes), (["applied"], []))

    def test_duplicate_stops_if_the_survivor_is_inactive(self):
        self.start(account("a"), account("b", lifetime_revenue=9))
        self.crm.accounts["b"]["status"] = "Inactive"
        self.assertEqual((self.apply(), self.crm.writes), (["approved"], []))

    def test_every_write_is_logged(self):
        self.start(account("a", parent="HV"))
        self.crm.fail_next = "refuse"
        self.apply()
        self.apply()
        log = self.db.execute("SELECT * FROM writes ORDER BY id").fetchall()
        self.assertEqual([r["result"] for r in log], ["error: the CRM refused the write", "ok"])
        self.assertEqual((log[1]["account_id"], json.loads(log[1]["before"]), json.loads(log[1]["after"])),
                         ("a", {"parent_id": "HV"}, {"parent_id": "BH"}))

    def test_rerun_after_applying_or_rejecting_adds_nothing(self):
        self.start(account("a", "Elm Campus", "CT"), account("b", "Elm Centre", "HV"), account("d", **GONE),
                   sites=[ELM, {**ELM, "name": "Bellhaven of Oak", "street": "2 Oak Rd", "city": "Oak", "zip": "44444"}],
                   approve=False)
        for i, p in enumerate(state.load(self.db)):
            state.decide(self.db, p["key"], "rejected" if i == 0 else "approved")
        self.apply()
        self.assertEqual(self.propose()["new"], 0)


if __name__ == "__main__":
    unittest.main()
