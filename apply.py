"""Applies approved proposals. This is the only code that writes to the CRM.

Before every write it re-reads the live account and stops if anything that
mattered to the decision has changed. A stopped proposal stays approved, so it
can be retried or undone.
"""
import json

import state
from match import billing_unknown, crm_place, is_settled, norm, sop_applies


class Stop(Exception):
    """This change is no longer safe to make. Nothing more is written for it."""


def apply_approved(db, crm):
    """Apply every approved proposal and return how each one went."""
    started, results = state.now(), []
    for p in [p for p in state.load(db) if p["status"] == "approved"]:
        try:
            status, result = "applied", apply_one(db, crm, p)
        except Exception as error:   # one failure shouldn't block the others
            status, result = "approved", f"Not applied: {error}"
        with db:
            db.execute("UPDATE proposals SET status = ?, result = ?, attempted_at = ? WHERE key = ?",
                       (status, result, started, p["key"]))
        results.append({"key": p["key"], "status": status, "result": result})
    return results


def apply_one(db, crm, p):
    done = []
    if p["create"]:
        done += create_and_link(db, crm, p)
    for account_id, changes in p["update"].items():
        done.append(update(db, crm, p, account_id, changes))
    return " ".join(done) or "Nothing to write."


# ---- creating accounts, including the SOP case ----

def create_and_link(db, crm, p):
    # 1. Check the old accounts first, so nothing is created if the SOP no longer applies.
    for old_id in p["link_old"]:
        old = crm.get_account(old_id)
        check_billing(p, old)
        if not sop_applies(old):
            raise Stop("the old account no longer has both revenue and open AR.")
        if old["chow_current_account"] and old["chow_current_account"] != p["new_id"]:
            raise Stop("the old account is already linked to another account.")

    # 2. Create the new account, unless an earlier attempt already did.
    new_id, message = p["new_id"], "Used the account created earlier."
    if not new_id:
        new_id = find_existing(crm, p)
        message = "Used an existing account."
        if not new_id:
            new_id = write(db, p, "create", None, None, p["create"],
                           lambda: crm.create_account(p["create"]))["account_id"]
            message = "Created the account."
        with db:   # save the id straight away, so a retry can't create a second one
            db.execute("UPDATE proposals SET new_id = ? WHERE key = ?", (new_id, p["key"]))
    verify(crm, new_id, p["create"])

    # 3. Link the old accounts to it. Nothing else on them changes.
    done = [message]
    for old_id in p["link_old"]:
        done.append(update(db, crm, p, old_id, {"chow_current_account": ["", new_id]}))
    return done


def find_existing(crm, p):
    """Covers a create that reached the CRM but whose reply was lost."""
    here = [a for a in crm.get_all("accounts") if crm_place(a) == crm_place(p["create"])
            and a["account_id"] not in p["link_old"] and not is_settled(a)]
    for a in here:
        if a["parent_id"] == p["create"]["parent_id"] and norm(a["name"]) == norm(p["create"]["name"]):
            return a["account_id"]
    if here:
        raise Stop(f"{here[0]['name']} ({here[0]['account_id']}) is now at this address.")
    return None


# ---- updating accounts ----

def update(db, crm, p, account_id, changes):
    live = crm.get_account(account_id)
    todo = {field: new for field, (old, new) in changes.items() if (live[field] or "") != (new or "")}
    if not todo:
        return "Already correct, nothing written."
    check_billing(p, live)
    if "parent_id" in todo and sop_applies(live):
        raise Stop("the account has revenue and open AR, so the SOP says not to move it.")
    for field in todo:
        if (live[field] or "") != (changes[field][0] or ""):
            raise Stop(f"{field} changed in the CRM since this was reviewed.")
    if is_settled(live) and not {"duplicate_of_account", "chow_current_account"} & set(todo):
        raise Stop("the account is now linked as a duplicate or ownership change.")
    if "duplicate_of_account" in todo and crm.get_account(todo["duplicate_of_account"])["status"] != "Active":
        raise Stop("the account being kept is no longer Active.")
    write(db, p, "update", account_id, {field: live[field] for field in todo}, todo,
          lambda: crm.update_account(account_id, todo))
    verify(crm, account_id, todo)
    return "Linked the old account." if account_id in p["link_old"] else "Updated the account."


# ---- safety checks and the log ----

def check_billing(p, live):
    """The SOP check, on live numbers, right before writing."""
    if billing_unknown(live):
        raise Stop("revenue or AR is blank, so the SOP can't be checked.")
    reviewed = next(a for a in p["accounts"] if a["account_id"] == live["account_id"])
    if sop_applies(live) != sop_applies(reviewed):
        raise Stop("revenue or AR changed since this was reviewed, which changes what the SOP requires.")


def verify(crm, account_id, expected):
    live = crm.get_account(account_id)
    wrong = [field for field, value in expected.items() if (live[field] or "") != (value or "")]
    if wrong:
        raise Stop(f"the CRM didn't save {', '.join(wrong)} on {account_id}.")


def write(db, p, action, account_id, before, after, call):
    """Log the write before sending it, then record how it went."""
    with db:
        log_id = db.execute("""INSERT INTO writes (at, key, action, account_id, before, after, result)
            VALUES (?, ?, ?, ?, ?, ?, 'sent, no reply yet')""",
            (state.now(), p["key"], action, account_id, json.dumps(before), json.dumps(after))).lastrowid
    try:
        reply = call()
        account_id = account_id or reply["account_id"]
        result = "ok"
        return reply
    except Exception as error:
        result = f"error: {error}"
        raise
    finally:
        with db:
            db.execute("UPDATE writes SET result = ?, account_id = ? WHERE id = ?", (result, account_id, log_id))
