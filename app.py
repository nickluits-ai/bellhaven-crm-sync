"""The review queue. Run: .venv/bin/python app.py, then open http://127.0.0.1:5050

Approving only records a decision. Nothing is written until Apply is pressed.
"""
import threading
from urllib.parse import urlencode

from flask import Flask, abort, redirect, render_template, request, url_for

import crm as real_crm
import state
from apply import apply_approved

CONFIDENCE = ["High", "Medium", "Low"]
STATUSES = ["pending", "approved", "rejected", "applied"]
FIELDS = {"name": "Name", "parent_id": "Parent", "billing_street": "Street", "billing_city": "City",
          "billing_state": "State", "billing_zip": "Zip", "care_type": "Care type", "phone": "Phone",
          "status": "Status", "note": "Note", "duplicate_of_account": "Duplicate of",
          "chow_current_account": "CHOW account"}
applying = threading.Lock()   # two clicks on Apply must not run at once


# ---- turning a proposal into what the page shows ----

def show(p, field, value):
    """Show 'Name (id)' instead of a bare account id."""
    if not value:
        return ""
    return f"{p['names'].get(value, 'New account')} ({value})" if field in (
        "parent_id", "duplicate_of_account", "chow_current_account") else value


def diffs(p):
    """One table per account that would change: (heading, account id, [(field, before, after)])."""
    tables = []
    if p["create"]:
        new = p["create"]
        address = f"{new['billing_street']}, {new['billing_city']}, {new['billing_state']} {new['billing_zip']}"
        tables.append(("New account", p["new_id"] or "", [
            ("Address" if f == "billing_street" else FIELDS[f], "", address if f == "billing_street" else show(p, f, v))
            for f, v in new.items() if f not in ("billing_city", "billing_state", "billing_zip")]))
    for old_id in p["link_old"]:
        tables.append((p["names"][old_id], old_id,
                       [(FIELDS["chow_current_account"], "", p["new_id"] or "The new account's id")]))
    for account_id, changes in p["update"].items():
        tables.append((p["names"][account_id], account_id,
                       [(FIELDS[f], show(p, f, old), show(p, f, new)) for f, (old, new) in changes.items()]))
    return tables


def evidence(p):
    """Rows comparing the website with each CRM account."""
    site = p["website"] or {}
    accounts = p["accounts"]
    rows = [
        ("Name", site.get("name"), [a["name"] for a in accounts]),
        ("Street", site.get("street"), [a["billing_street"] for a in accounts]),
        ("City", site and f"{site['city']}, {site['state']} {site['zip']}",
         [f"{a['billing_city']}, {a['billing_state']} {a['billing_zip']}" for a in accounts]),
        ("Care", " + ".join(site.get("care", [])), [a["care_type"] for a in accounts]),
        ("Phone", site.get("phone"), [a["phone"] for a in accounts]),
        ("Administrator" if site else "Contacts", site.get("admin"), [", ".join(a["people"]) for a in accounts]),
        ("Parent", site and "Bellhaven Senior Living", [p["names"].get(a["parent_id"], "") for a in accounts]),
        ("Status", "", [a["status"] for a in accounts]),
        ("Revenue", "", [money(a["lifetime_revenue"]) for a in accounts]),
        ("Open AR", "", [money(a["outstanding_ar"]) for a in accounts]),
        ("Account id", "", [a["account_id"] for a in accounts]),
    ]
    return rows


def money(value):
    return "blank" if value is None else f"${value:,.0f}"


def facility(p):
    return p["website"]["name"] if p["website"] else p["accounts"][0]["name"]


def risk(p):
    """High confidence first, then anything that needs judgment."""
    return p["judgment"], CONFIDENCE.index(p["confidence"]), p["kind"], facility(p)


def is_safe(p):
    return p["status"] == "pending" and p["confidence"] == "High" and not p["judgment"]


# ---- pages ----

def create_app(db_path=state.PATH, crm=real_crm):
    app = Flask(__name__)
    app.jinja_env.globals.update(diffs=diffs, evidence=evidence, facility=facility)

    @app.before_request
    def local_only():
        """Other websites open in the same browser must not be able to press our buttons."""
        origin = request.headers.get("Origin")
        if request.host.split(":")[0] not in ("127.0.0.1", "localhost") or (
                request.method == "POST" and origin and origin != request.host_url.rstrip("/")):
            abort(403)

    def everything():
        db = state.connect(db_path)
        proposals = sorted(state.load(db), key=risk)
        count = {s: sum(p["status"] == s for p in proposals) for s in STATUSES}
        return db, proposals, count

    @app.get("/")
    def queue():
        _, proposals, count = everything()
        chosen = {name: request.args.get(name, "") for name in ("status", "kind", "confidence", "q")}
        chosen["status"] = chosen["status"] or ("pending" if count["pending"] else "all")
        words = chosen["q"].lower()
        shown = [p for p in proposals
                 if chosen["status"] in ("all", p["status"])
                 and chosen["kind"] in ("", p["kind"])
                 and chosen["confidence"] in ("", p["confidence"])
                 and words in " ".join([facility(p), p["title"], p["kind"], *p["why"], *p["names"].values(),
                                        *(a["account_id"] for a in p["accounts"])]).lower()]
        return render_template("queue.html", proposals=shown, total=len(proposals), count=count, chosen=chosen,
                               kinds=sorted({p["kind"] for p in proposals}), confidences=CONFIDENCE, statuses=STATUSES,
                               safe=sum(is_safe(p) for p in proposals), back=urlencode(chosen))

    @app.post("/decide/<key>")
    def decide(key):
        db, _, _ = everything()
        if request.form["status"] not in ("approved", "rejected", "pending"):
            abort(400)
        state.decide(db, key, request.form["status"], request.form.get("reason", "").strip())
        return redirect(url_for("queue") + "?" + request.form.get("back", "") + "#" + request.form.get("next", ""))

    @app.route("/approve-high", methods=["GET", "POST"])
    def approve_high():
        """GET shows what would be approved. POST approves exactly the list that was shown."""
        db, proposals, count = everything()
        if request.method == "GET":
            return render_template("confirm.html", proposals=[p for p in proposals if is_safe(p)], count=count, total=len(proposals))
        shown = request.form.getlist("key")
        for p in proposals:
            if is_safe(p) and p["key"] in shown:
                state.decide(db, p["key"], "approved")
        return redirect(url_for("queue"))

    @app.post("/apply")
    def apply():
        if applying.acquire(blocking=False):
            try:
                apply_approved(state.connect(db_path), crm)
            finally:
                applying.release()
        return redirect(url_for("results"))

    @app.get("/results")
    def results():
        _, proposals, count = everything()
        latest = max((p["attempted_at"] or "" for p in proposals), default="")
        return render_template("results.html", proposals=[p for p in proposals if latest and p["attempted_at"] == latest],
                               count=count, total=len(proposals))

    return app


if __name__ == "__main__":
    create_app().run(port=5050)
