"""The daily job: read the website and CRM, then save new proposals. Never writes to the CRM."""
from collections import Counter

import crm
import state
from match import match
from scrape import scrape


def main():
    locations = scrape()
    accounts, contacts = crm.get_all("accounts"), crm.get_all("contacts")
    print(f"Read {len(locations)} website locations, {len(accounts)} accounts, {len(contacts)} contacts.")
    proposals = match(locations, accounts, contacts)
    for kind, count in Counter(p["kind"] for p in proposals).items():
        print(f"  {count:>2}  {kind}")
    counts = state.save(state.connect(), proposals)
    print("Saved: " + ", ".join(f"{n} {name}" for name, n in counts.items()) + ".")


if __name__ == "__main__":
    main()
