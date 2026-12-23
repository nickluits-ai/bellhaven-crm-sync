# Investigation Rules

Nothing becomes a proposal unless it passes these rules. Earlier notes and
expected outcomes are claims to test, not evidence.

## Ground rules

1. **Read-only.** Investigation only reads the website and CRM. Writes happen only through approved proposals.
2. **Facts and guesses stay separate.** Label each finding *seen*, *inferred* or *unknown*, with its source.
3. **Try to disprove it.** Each case includes the best argument against its conclusion.
4. **Blank is not zero.** Missing revenue, AR or parent data stops the case.
5. **When unsure, ask.** Never pick the likeliest answer to clear the queue.

## Matching rules

| Decision | Required evidence | Never enough alone |
|---|---|---|
| Same facility | Same street number, street, city and state (a different zip is flagged, not a blocker) | Name, city, phone or zip |
| Address conflict (typo, PO Box) | Exact name + city + state, no competing account, human review | A similar name |
| Duplicate | Same facility, with every account at that address compared | Similar names |
| Wrong parent | Facility is on Bellhaven's site and the address matches | "Bellhaven" in the name, or a Harborview/Cedar Trail parent |
| Sale | Off the site, plus another operator's account at the same address | Missing from the site |
| Create | No match in all accounts by address, name or city, including inactive ones | No match under Bellhaven |

- **A shared address can also mean a sale.** Before calling accounts duplicates, check their parents, billing and status. If the losing account has any billing history, a human decides.
- Normalize abbreviations before comparing addresses (St/Street, W/West, NW/Northwest, Pk/Pike).

## SOP: moving an account to a different parent

Check billing before proposing, and again right before writing.

- **`lifetime_revenue` > 0 and `outstanding_ar` > 0:** leave the old account as it is. Create a new account under the correct parent, then set `chow_current_account` on the old account to the new account's id.
- **Otherwise:** re-parent the existing account directly.
- **Either value missing:** stop and ask.

## Known traps

- Carlisle, PA and New Carlisle, OH are different facilities. City and state must agree.
- Amberly Manor and Union Square have CRM lookalikes at other addresses (from earlier notes, to be verified).
- The site says only "select" Cedar Trail communities joined Bellhaven. Harborview facilities also need their own match on the site.
- Parent company accounts are not facilities, so they can't be orphans or duplicates.
- Bellhaven Meadows of Findlay is missing from the site's directory but linked from the homepage.

## Layout for each investigation

1. Website record and link
2. Every possible CRM account, side by side
3. What agrees and what conflicts
4. Parent, revenue, AR and SOP result
5. Best argument against the conclusion
6. Conclusion, confidence and what is still unknown
7. Exact fields that would change

## Scope

All 35 website locations, every other account under Bellhaven, and any account sharing an address with either group.

## Decisions made (Dec 22, 2026)

These settle how each case is proposed. Each change still needs approval in the review app before it's written to the CRM.

- **Kettering:** keep Kettering Care Centre (`001WR41PYNWXCAE2X4`), re-parent it to Bellhaven and rename it. Mark the other two as duplicates.
- **Sandusky:** set only `chow_current_account` on the old account, pointing to Millstone Care of Sandusky (`0017JP8Z1UQ763BVK3`). No note or status change.
- **Alliance and Coldwater:** set to Needs Review with a note. Keep the Bellhaven parent.

## Settled cases must stay settled

- An account with `chow_current_account` or `duplicate_of_account` filled in is resolved. Don't flag it again as a duplicate, wrong parent or missing from the site.

## Before the schedule goes live

- `state.db` must persist between runs. Move it to shared storage, or run the job with cron on one machine.
