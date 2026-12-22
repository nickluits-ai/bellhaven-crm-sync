"""An in-memory stand-in for crm.py, so tests never touch the real CRM."""
import copy


class FakeCRM:
    def __init__(self, accounts, contacts=()):
        self.accounts = {a["account_id"]: copy.deepcopy(a) for a in accounts}
        self.contacts = list(contacts)
        self.writes = []          # every write that reached the "CRM"
        self.fail_next = None     # "refuse" = not saved; "lose reply" = saved, then an error

    def get_all(self, kind):
        return copy.deepcopy(list(self.accounts.values()) if kind == "accounts" else self.contacts)

    def get_account(self, account_id):
        return copy.deepcopy(self.accounts[account_id])

    def create_account(self, fields):
        new_id = f"NEW{len(self.accounts):03}"
        blank = {"lifetime_revenue": 0, "outstanding_ar": 0, "chow_current_account": "",
                 "duplicate_of_account": "", "note": ""}
        return self._save("create", new_id, {**blank, **fields, "account_id": new_id})

    def update_account(self, account_id, fields):
        return self._save("update", account_id, fields)

    def _save(self, action, account_id, fields):
        failure, self.fail_next = self.fail_next, None
        if failure == "refuse":
            raise RuntimeError("the CRM refused the write")
        self.writes.append((action, account_id, dict(fields)))
        account = self.accounts.setdefault(account_id, {})
        account.update(fields)
        parent = self.accounts.get(account.get("parent_id"))
        account["parent_name"] = parent["name"] if parent else ""
        if failure == "lose reply":
            raise RuntimeError("the connection dropped")
        return copy.deepcopy(account)
