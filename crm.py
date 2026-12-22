"""Talks to the CRM API. Only apply.py calls the two functions that write."""
import json
import os
import urllib.error
import urllib.request

API = "https://analyst-assessment-production.up.railway.app/api/v1"
HERE = os.path.dirname(os.path.abspath(__file__))


def token():
    """Use the BH_TOKEN environment variable, or the .env file next to this script."""
    if os.environ.get("BH_TOKEN"):
        return os.environ["BH_TOKEN"]
    with open(os.path.join(HERE, ".env")) as env:
        for line in env:
            if line.startswith("BH_TOKEN=") and line.strip() != "BH_TOKEN=":
                return line.split("=", 1)[1].strip()
    raise RuntimeError("BH_TOKEN is missing. Add it to .env.")


def send(method, path, body=None):
    request = urllib.request.Request(API + path, method=method, headers={
        "Authorization": "Bearer " + token(), "Content-Type": "application/json"},
        data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        raise RuntimeError(f"The CRM refused {method} {path}: {error.code} {error.read().decode()[:300]}")


def get(path):
    return send("GET", path)


def get_account(account_id):
    return get(f"/accounts/{account_id}")


def create_account(fields):
    return send("POST", "/accounts", fields)


def update_account(account_id, fields):
    return send("PATCH", f"/accounts/{account_id}", fields)


def get_all(kind):
    """Every record of a kind ('accounts' or 'contacts'), checked against the API's own total."""
    records, page = [], 1
    while True:
        body = get(f"/{kind}?page={page}&page_size=50")
        rows = next(value for value in body.values() if isinstance(value, list))
        records += rows
        if not rows or len(records) >= body["total"]:
            break
        page += 1
    if len(records) != body["total"]:
        raise RuntimeError(f"Got {len(records)} {kind}, but the CRM says {body['total']}.")
    return records
