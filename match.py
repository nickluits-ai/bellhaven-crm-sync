"""Compares website locations with CRM accounts and proposes changes.

Nothing here writes to the CRM. The rules are explained in RULES.md.
"""
import hashlib
import json
import re
from difflib import SequenceMatcher

OPERATOR = "Bellhaven Senior Living"
# From the website's About page: the whole Harborview family joined, but only
# "select" Cedar Trail communities. Used only to break a tie between duplicates.
ACQUIRED = ["Harborview Care Group", "Cedar Trail Communities"]
CARE = {"Short-Term Rehabilitation & Nursing": "Skilled Nursing",
        "Memory Support": "Memory Care",
        "Assisted Living": "Assisted Living"}
SHORT = {"street": "st", "avenue": "ave", "road": "rd", "drive": "dr", "lane": "ln",
         "boulevard": "blvd", "pike": "pk", "court": "ct", "place": "pl", "parkway": "pkwy",
         "north": "n", "south": "s", "east": "e", "west": "w",
         "northeast": "ne", "northwest": "nw", "southeast": "se", "southwest": "sw"}
SAME_NAME_STYLE = 0.8   # above this, a name difference is spelling, not a rename
LOOKALIKE = 0.75        # above this, mention the account as a lookalike


def norm(text):
    words = re.sub(r"[^\w\s]", "", (text or "").lower()).split()
    return " ".join(SHORT.get(word, word) for word in words)


def similar(a, b):
    return SequenceMatcher(None, norm(a), norm(b)).ratio()


def lookalike(a, b):
    """Compare names without the operator, or every 'Bellhaven of ...' looks alike."""
    a, b = (" ".join(w for w in norm(x).split() if w not in ("bellhaven", "of", "at", "the")) for x in (a, b))
    return SequenceMatcher(None, a, b).ratio()


def operator(acct):
    return acct["parent_name"].replace(" (Parent Account)", "") or "no parent"


def site_place(loc):
    return norm(loc["street"]), norm(loc["city"]), loc["state"]


def crm_place(acct):
    return norm(acct["billing_street"]), norm(acct["billing_city"]), acct["billing_state"]


def is_settled(acct):
    """Already linked as a duplicate or an ownership change, so leave it alone."""
    return bool(acct["duplicate_of_account"] or acct["chow_current_account"])


def billing_unknown(acct):
    return acct["lifetime_revenue"] is None or acct["outstanding_ar"] is None


def sop_applies(acct):
    """The SOP: revenue history AND open AR means the old account must not move."""
    return acct["lifetime_revenue"] > 0 and acct["outstanding_ar"] > 0


def money(acct):
    return f"${acct['lifetime_revenue']:,.0f} revenue and ${acct['outstanding_ar']:,.0f} open AR"


def add_note(acct, text):
    return (acct["note"] + "\n" + text) if acct["note"] else text


class Matcher:
    def __init__(self, locations, accounts, contacts):
        self.locations = locations
        self.parents = {a["account_id"]: a for a in accounts if not a["billing_street"] and not a["parent_id"]}
        self.facilities = [a for a in accounts if a["account_id"] not in self.parents]
        self.contacts = contacts
        self.bellhaven = next(i for i, a in self.parents.items() if a["name"].startswith(OPERATOR))
        self.used = set()       # accounts already matched to a location
        self.proposals = []

    # ---- helpers ----

    def is_ours(self, acct):
        return acct["parent_id"] == self.bellhaven

    def people(self, acct):
        return [c["name"] for c in self.contacts if c["account_id"] == acct["account_id"]]

    def signals(self, loc, acct):
        """Supporting evidence. Useful, but never enough to match on alone."""
        return {"phone": acct["phone"] == loc["phone"], "administrator": loc["admin"] in self.people(acct)}

    def propose(self, kind, loc, title, why, doubts, confidence, accounts,
                update=None, create=None, link_old=None, judgment=False):
        """why[0] is the one-sentence reason shown in the queue.

        update = {account_id: {field: [old, new]}}; link_old = accounts whose CHOW field gets the new id.
        """
        proposal = {
            "kind": kind, "title": title, "why": why, "doubts": doubts or ["None found."],
            "confidence": confidence, "judgment": judgment, "website": loc,
            "accounts": [{**a, "people": self.people(a)} for a in accounts],
            "names": {**{i: operator({"parent_name": a["name"]}) for i, a in self.parents.items()},
                      **{a["account_id"]: a["name"] for a in accounts}},
            "update": update or {}, "create": create, "link_old": link_old or [],
        }
        # Same change = same key, so a decided proposal is never raised again.
        # Notes and phones are left out: a reworded note or new phone isn't a new decision.
        # Don't change this recipe once decisions exist, or every item would come back.
        target = {i: {f: v[1] for f, v in fields.items() if f != "note"}
                  for i, fields in proposal["update"].items()}
        new = {f: v for f, v in (create or {}).items() if f != "phone"}
        basis = json.dumps([kind, target, new, sorted(proposal["link_old"])], sort_keys=True)
        proposal["key"] = hashlib.sha256(basis.encode()).hexdigest()[:16]
        self.proposals.append(proposal)

    def new_account(self, loc):
        return {"name": loc["name"], "parent_id": self.bellhaven, "billing_street": loc["street"],
                "billing_city": loc["city"], "billing_state": loc["state"], "billing_zip": loc["zip"],
                "care_type": CARE[loc["care"][0]], "phone": loc["phone"], "status": "Active"}

    # ---- the rules ----

    def run(self):
        for loc in self.locations:
            self.match_location(loc)
        for acct in self.facilities:
            if (self.is_ours(acct) and acct["account_id"] not in self.used
                    and not is_settled(acct) and acct["status"] == "Active"):
                self.missing_from_site(acct)
        return self.proposals

    def match_location(self, loc):
        open_accounts = [a for a in self.facilities if not is_settled(a)]
        found = [a for a in open_accounts if crm_place(a) == site_place(loc)]
        if not found:   # address typo or PO box: same exact name, city and state
            by_name = [a for a in open_accounts if norm(a["name"]) == norm(loc["name"])
                       and (norm(a["billing_city"]), a["billing_state"]) == (norm(loc["city"]), loc["state"])]
            found = by_name if len(by_name) == 1 else []
        self.used |= {a["account_id"] for a in found}

        if not found:
            return self.create(loc)
        if any(billing_unknown(a) for a in found):
            return self.propose("Check billing", loc, f"{loc['name']}: billing is blank",
                                ["Revenue or AR is missing, so the SOP can't be checked. Blank isn't zero."],
                                [], "Low", found, judgment=True)

        # Accounts the SOP says we can't move. Everything else can be edited directly.
        frozen = [a for a in found if not self.is_ours(a) and sop_applies(a)]
        movable = [a for a in found if a not in frozen]
        if not movable:
            return self.sop_create(loc, frozen)
        survivor, tied = self.pick_survivor(loc, movable)
        for acct in frozen:
            self.link_sold(loc, acct, survivor, "The SOP keeps this account in place, and a current account already exists.")
        for acct in movable:
            if acct is not survivor:
                self.duplicate(loc, acct, survivor, tied)
        self.fix_fields(loc, survivor, tied)

    def pick_survivor(self, loc, accounts):
        """Billing history, then right parent, then exact name, then website evidence."""
        def score(a):
            return (a["lifetime_revenue"] > 0, self.is_ours(a), norm(a["name"]) == norm(loc["name"]),
                    sum(self.signals(loc, a).values()), len(self.people(a)))

        def tie_break(a):
            operators = [i for i, name in enumerate(ACQUIRED) if a["parent_name"].startswith(name)]
            return (operators[0] if operators else len(ACQUIRED), a["account_id"])

        best = max(score(a) for a in accounts)
        top = sorted((a for a in accounts if score(a) == best), key=tie_break)
        return top[0], len(top) > 1

    def create(self, loc):
        lookalikes = [a for a in self.facilities if a["billing_zip"] == loc["zip"]
                      or norm(a["billing_city"]) == norm(loc["city"])
                      or lookalike(a["name"], loc["name"]) >= LOOKALIKE]
        lookalikes.sort(key=lambda a: -lookalike(a["name"], loc["name"]))
        near = [a for a in lookalikes if a["billing_zip"] == loc["zip"]]
        doubts = [f"{a['name']} looks similar, but is at {a['billing_street']}, {a['billing_city']}, "
                  f"{a['billing_state']} under {operator(a)}." for a in lookalikes[:3]]
        self.propose("Create account", loc, f"Create {loc['name']}",
                     ["On Bellhaven's website, and no CRM account has this address, or this name in this city."],
                     doubts, "Medium" if near else "High", lookalikes[:3],
                     create=self.new_account(loc), judgment=bool(near))

    def sop_create(self, loc, frozen):
        old = frozen[0]
        self.propose("SOP: new account, link old", loc, f"New Bellhaven account for {loc['name']}",
                     [f"Under {operator(old)} with {money(old)}, so the SOP says to create a new account and link the old one.",
                      "It's on Bellhaven's website, so the new account belongs under Bellhaven."],
                     self.mismatch_doubts(loc, old), "High", frozen,
                     create=self.new_account(loc), link_old=[a["account_id"] for a in frozen], judgment=True)

    def duplicate(self, loc, loser, survivor, tied):
        doubts = []
        if tied:
            doubts.append("The accounts tie on evidence, so which one to keep is a judgment call.")
        if loser["lifetime_revenue"] > 0:
            doubts.append(f"This copy has billing history ({money(loser)}).")
        if not self.is_ours(loser) and loser["parent_name"]:
            doubts.append("A different parent could mean an ownership change, not a duplicate entry.")
        if self.people(loser):
            doubts.append("Its contacts stay on the inactive account: " + ", ".join(self.people(loser)) + ".")
        self.propose("Mark as duplicate", loc, f"{loser['name']} duplicates {survivor['name']}",
                     ["Both accounts are at the same address, and the website lists one community there.",
                      f"Keeping {survivor['account_id']} because it has the stronger evidence." if not tied else
                      f"Keeping {survivor['account_id']}: its operator is the likelier source, per the website's About page."],
                     doubts, "Low" if tied else "High" if any(self.signals(loc, survivor).values()) else "Medium", [loser, survivor],
                     update={loser["account_id"]: {
                         "status": [loser["status"], "Inactive"],
                         "duplicate_of_account": ["", survivor["account_id"]],
                         "note": [loser["note"], add_note(loser, f"Duplicate of {survivor['name']} ({survivor['account_id']}): same address.")],
                     }}, judgment=True)

    def mismatch_doubts(self, loc, acct):
        signals = self.signals(loc, acct)
        missing = [name for name, agrees in signals.items() if not agrees]
        if len(missing) == 2:
            return ["Neither the website's phone nor its administrator is on the CRM account."]
        return [f"The website's {name} isn't on the CRM account." for name in missing]

    def fix_fields(self, loc, acct, tied):
        """One proposal per account, so a move can't land without its rename."""
        changes, why, kinds, doubts = {}, [], [], self.mismatch_doubts(loc, acct)
        if not self.is_ours(acct):
            changes["parent_id"] = [acct["parent_id"], self.bellhaven]
            now = f"is under {operator(acct)}" if acct["parent_id"] else "has no parent"
            why.append(f"On Bellhaven's website, but {now} in the CRM. With {money(acct)}, the SOP allows a direct move.")
            kinds.append("Move to Bellhaven")
        if acct["name"] != loc["name"]:
            changes["name"] = [acct["name"], loc["name"]]
            if similar(acct["name"], loc["name"]) >= SAME_NAME_STYLE:
                why.append("Same facility, but the website spells the name differently.")
                doubts.append("The name edit is cosmetic.")
                kinds.append("Small name fix")
            else:
                why.append("Same address, but the website uses a new name.")
                changes["note"] = [acct["note"], add_note(acct, f"Formerly {acct['name']}.")]
                kinds.append("Rename")
        address = {"billing_street": loc["street"], "billing_zip": loc["zip"]}
        for field, value in address.items():
            if norm(acct[field]) != norm(value):
                changes[field] = [acct[field], value]
                why.append(f"The website's address has {value}, but the CRM has {acct[field] or 'nothing'}.")
                kinds.append("Fix address")
        if "billing_street" in changes and "box" in norm(acct["billing_street"]).split():
            changes["note"] = [acct["note"], add_note(acct, f"Previous billing address: {acct['billing_street']}.")]
            doubts.append("The PO box could still be a valid billing address, so it's kept in a note.")
        offered = [CARE[c] for c in loc["care"]]
        if acct["care_type"] not in offered:
            changes["care_type"] = [acct["care_type"], offered[0]]
            why.append(f"The website offers {' and '.join(loc['care'])}.")
            kinds.append("Fix care type")
        if acct["status"] == "Inactive":
            changes["status"] = ["Inactive", "Active"]
            why.append("Marked Inactive, but the website lists it as open.")
            kinds.append("Reactivate")
        if not changes:
            return
        if tied:
            doubts.append("Other accounts at this address tie with this one, so keeping it is a judgment call.")
        unconfirmed = not any(self.signals(loc, acct).values())
        self.propose(kinds[0], loc, f"{acct['name']}: {', '.join(k[0].lower() + k[1:] for k in dict.fromkeys(kinds))}", why, doubts,
                     "Low" if tied else "Medium" if "Rename" in kinds and unconfirmed else "High", [acct],
                     update={acct["account_id"]: changes},
                     judgment=tied or "Reactivate" in kinds or ("Rename" in kinds and unconfirmed)
                     or "billing_street" in changes)

    def missing_from_site(self, acct):
        others = [a for a in self.facilities if crm_place(a) == crm_place(acct) and a["parent_id"]
                  and not self.is_ours(a) and not is_settled(a) and a["status"] == "Active"]
        if billing_unknown(acct):
            return self.propose("Check billing", None, f"{acct['name']}: billing is blank",
                                ["Not on the website, and revenue or AR is missing."], [], "Low", [acct], judgment=True)
        if len(others) == 1 and sop_applies(acct):
            return self.link_sold(None, acct, others[0], f"It has {money(acct)}, so the SOP says to leave the old account in place.")
        doubts = ["Being off the website doesn't prove it closed or was sold."]
        doubts += [f"{a['name']} ({operator(a)}) is at the same address." for a in others]
        note = "Not listed on Bellhaven's website. Confirm whether it closed or changed owners."
        self.propose("Flag for review", None, f"{acct['name']} isn't on the website",
                     ["Under Bellhaven in the CRM, but no website location has its address."],
                     doubts, "High", [acct] + others,
                     update={acct["account_id"]: {"status": [acct["status"], "Needs Review"],
                                                  "note": [acct["note"], add_note(acct, note)]}}, judgment=True)

    def link_sold(self, loc, old, current, reason):
        why = [("Not on Bellhaven's website, and " if loc is None else "") +
               f"{current['name']} ({operator(current)}) is at the same address.", reason]
        self.propose("Link to current owner", loc, f"Link {old['name']} to {current['name']}", why,
                     ["No source states a sale. It's inferred from the shared address."], "Medium", [old, current],
                     update={old["account_id"]: {"chow_current_account": ["", current["account_id"]]}}, judgment=True)


def match(locations, accounts, contacts):
    return Matcher(locations, accounts, contacts).run()
