# Bellhaven CRM Sync

Compares the communities on Bellhaven Senior Living's website with the CRM, and proposes fixes. A person approves or rejects each one in a local review app. Nothing is written to the CRM until an approved change is applied.

Bellhaven is a fictional operator, made up for this exercise.

## Run it

You need Python 3.9 or newer and a CRM token.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env                # then paste your token after BH_TOKEN=
.venv/bin/python pipeline.py        # reads the website and CRM, saves proposals
.venv/bin/python app.py             # review at http://127.0.0.1:5050
```

Run the tests, which use made-up data and a fake CRM:

```bash
.venv/bin/python -m unittest discover tests
```

## How it works

```
website -> scrape.py --+
                       +-> match.py -> state.db -> app.py -> apply.py -> CRM
CRM -----> crm.py -----+              (decisions)  (review)  (the only writer)
```

| File | What it does |
|---|---|
| `scrape.py` | Reads every community page. Stops if it finds fewer than the homepage says there are. |
| `crm.py` | Talks to the CRM API. |
| `match.py` | Matches locations to accounts and proposes changes, with evidence and doubts. |
| `state.py` | Saves proposals, decisions and a log of every write in `state.db`. |
| `pipeline.py` | The daily job: scrape, match, save. Never writes to the CRM. |
| `app.py` | The review queue. |
| `apply.py` | Applies approved changes. The only code that writes to the CRM. |

## Matching rules

1. **Address first.** Street, city and state must agree after abbreviations are normalized. Names change when a facility is sold, so a similar name is never enough.
2. **Exact name as a fallback.** If no address matches, one account with the same name, city and state is accepted. This catches a PO box or an address typo.
3. **Several accounts at one address:** keep the one with billing history, then the right parent, the exact name, and a matching phone or administrator. The others are marked as duplicates.
4. **No match:** propose a new account, and show any lookalikes.
5. **Under Bellhaven but not on the website:** flag it for review. If it has revenue and open AR, and another operator has an account at the same address, link the two instead.

[RULES.md](RULES.md) has the full rules, and [investigations/](investigations/) has the evidence for each case.

## The billing SOP

An account with both lifetime revenue and outstanding AR is never moved. The tool creates a new account under the right parent, then sets `chow_current_account` on the old one and changes nothing else on it. Billing is checked when the change is proposed, and again on live data right before writing.

## Safe re-runs

- Each proposal has a key built from the change itself, so the same change is never proposed again once it's decided.
- A new account's id is saved as soon as it's created, so a retry can't create a second one.
- Before each write, the live account is read again. If a field being changed was edited since the review, that change stops and says why.

## Daily schedule

[.github/workflows/daily.yml](.github/workflows/daily.yml) is the schedule configuration. It isn't live. `state.db` holds the decisions and must persist between runs, so before turning it on, move that file to shared storage or run the job with cron on one machine.
