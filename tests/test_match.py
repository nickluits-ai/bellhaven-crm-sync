"""Tests the matching rules on small made-up examples. Run: python3 -m unittest discover tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import state
from match import match

NAMES = {"BH": "Bellhaven Senior Living (Parent Account)", "HV": "Harborview Care Group (Parent Account)",
         "CT": "Cedar Trail Communities (Parent Account)", "ML": "Millstone (Parent Account)", "": ""}


def account(id, name="Bellhaven of Elm", parent="BH", street="1 Main St", city="Elm", zip="11111", **extra):
    base = {"account_id": id, "name": name, "parent_id": parent, "parent_name": NAMES[parent],
            "billing_street": street, "billing_city": city, "billing_state": "OH", "billing_zip": zip,
            "care_type": "Assisted Living", "status": "Active", "phone": "", "lifetime_revenue": 0,
            "outstanding_ar": 0, "chow_current_account": "", "duplicate_of_account": "", "note": ""}
    return {**base, **extra}


PARENTS = [account(i, NAMES[i], "", "", "", "") for i in ("BH", "HV", "CT", "ML")]
ELM = {"name": "Bellhaven of Elm", "street": "1 Main Street", "city": "Elm", "state": "OH", "zip": "11111",
       "care": ["Assisted Living"], "admin": "Ann Lee", "phone": "555", "url": ""}


def run(*accounts, sites=(ELM,), contacts=()):
    return match(list(sites), PARENTS + list(accounts), list(contacts))


class MatchingRules(unittest.TestCase):
    def only(self, proposals, kind):
        self.assertEqual([p["kind"] for p in proposals], [kind])
        return proposals[0]

    def test_clean_match_ignores_street_abbreviations(self):
        self.assertEqual(run(account("a")), [])

    def test_no_account_creates_one(self):
        self.assertEqual(self.only(run(), "Create account")["create"]["parent_id"], "BH")

    def test_same_name_in_another_city_is_not_a_match(self):
        self.only(run(account("a", parent="ML", street="9 Oak Rd", city="Ash", zip="22222")), "Create account")

    def test_same_zip_different_street_is_not_a_match(self):
        p = self.only(run(account("a", "Elm Senior Living", "ML", street="9 Oak Rd")), "Create account")
        self.assertTrue(p["judgment"])

    def test_sop_needs_revenue_and_open_ar(self):
        p = self.only(run(account("a", parent="CT", lifetime_revenue=100, outstanding_ar=5)), "SOP: new account, link old")
        self.assertEqual((p["link_old"], p["update"]), (["a"], {}))
        for revenue, ar in ((100, 0), (0, 5), (0, 0)):
            p = self.only(run(account("a", parent="CT", lifetime_revenue=revenue, outstanding_ar=ar)), "Move to Bellhaven")
            self.assertEqual(p["update"]["a"], {"parent_id": ["CT", "BH"]})

    def test_open_ar_under_the_right_parent_is_fine(self):
        self.assertEqual(run(account("a", lifetime_revenue=100, outstanding_ar=5)), [])

    def test_blank_billing_stops_the_case(self):
        p = self.only(run(account("a", parent="CT", outstanding_ar=None)), "Check billing")
        self.assertEqual((p["update"], p["create"]), ({}, None))

    def test_duplicate_keeps_the_account_with_billing(self):
        p = self.only(run(account("a"), account("b", lifetime_revenue=9)), "Mark as duplicate")
        self.assertEqual(p["update"]["a"]["duplicate_of_account"], ["", "b"])

    def test_sop_account_beside_a_current_one_is_linked_not_inactivated(self):
        p = self.only(run(account("a"), account("b", parent="HV", lifetime_revenue=9, outstanding_ar=9)), "Link to current owner")
        self.assertEqual(p["update"], {"b": {"chow_current_account": ["", "a"]}})

    def test_tie_goes_to_harborview_and_needs_judgment(self):
        proposals = run(account("a", "Elm Campus", "CT"), account("b", "Elm Centre", "HV"), account("c", "Elm Nursing", ""))
        self.assertEqual({p["update"].get(i, {}).get("duplicate_of_account", [0, 0])[1]
                          for p in proposals for i in ("a", "c") if i in p["update"]}, {"b"})
        self.assertTrue(all(p["judgment"] for p in proposals))

    def test_missing_from_site(self):
        gone = dict(street="5 Lake Rd", city="Bay", zip="33333")
        self.only(run(account("a", **gone), sites=()), "Flag for review")
        p = self.only(run(account("a", lifetime_revenue=9, outstanding_ar=9, **gone),
                          account("m", "Millstone Bay", "ML", **gone), sites=()), "Link to current owner")
        self.assertEqual(p["update"], {"a": {"chow_current_account": ["", "m"]}})

    def test_settled_accounts_are_left_alone(self):
        self.assertEqual(run(account("a"), account("b", parent="CT", lifetime_revenue=9, outstanding_ar=9,
                                                   chow_current_account="a")), [])

    def test_po_box_and_zip_typo(self):
        p = self.only(run(account("a", street="PO Box 7")), "Fix address")
        self.assertIn("PO Box 7", p["update"]["a"]["note"][1])
        self.assertEqual(self.only(run(account("a", zip="11112")), "Fix address")["update"]["a"], {"billing_zip": ["11112", "11111"]})


class ReRuns(unittest.TestCase):
    def test_decided_items_never_come_back(self):
        db = state.connect(":memory:")
        proposals = run()
        self.assertEqual(state.save(db, proposals)["new"], 1)
        db.execute("UPDATE proposals SET status = 'rejected'")
        again = run(sites=({**ELM, "phone": "777"},))   # a new phone isn't a new decision
        self.assertEqual(state.save(db, again), {"new": 0, "still pending": 0, "already decided": 1, "outdated": 0})

    def test_unsupported_pending_items_become_outdated(self):
        db = state.connect(":memory:")
        state.save(db, run())
        self.assertEqual(state.save(db, [])["outdated"], 1)


if __name__ == "__main__":
    unittest.main()
