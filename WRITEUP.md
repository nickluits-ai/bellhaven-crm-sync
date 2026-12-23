# Writeup

## Matching approach

Address first: street number, street, city and state, with Rd/Road-style differences normalized. Zip is compared but doesn't decide a match, so Portsmouth still matched despite a swapped zip. A name alone never matches, because the CRM has lookalikes like an Amberly Manor in Colorado Springs and Carlisle, PA, vs. New Carlisle, OH. The one fallback is the same exact name in the same city and state, which caught Ashtabula, where the CRM had a PO box.

The scraper also catches Findlay, which is linked from the homepage but left out of the directory. For duplicates, the survivor is the one with billing history, then the one already under Bellhaven, then the one whose name matches the website. Revenue and AR are checked before any parent change and again right before the write.

**Result:** all 35 locations now map to one active Bellhaven account, from 29 approved changes.

**Judgment calls:**

- **Sandusky** looks sold to Millstone, so I left the old account as is and linked it to Millstone's existing account instead of creating a duplicate. That's unconfirmed, and I'd check with billing.
- **Alliance and Coldwater** are marked Needs Review, since nothing shows whether they closed or sold.

**Daily runs:** the schedule is configured in [daily.yml](.github/workflows/daily.yml) (a daily GitHub Actions cron, with a cron line for one machine as the alternative) but switched off. I left it off until decisions are kept in shared storage, since GitHub's runners start empty. Decisions are saved, so anything approved or rejected never comes back. A second run proposed 0 new changes.

**Demo video:** I had already applied Lima and Dayton, so I put both back to their old values to show a real review. I approved Lima and rejected Dayton on camera, then reopened and applied Dayton so the CRM matches the website.

## How I used AI tools

I spent 2.75 hours hands-on. Claude Code ran the build and tests between my sessions, so my time went into direction, review, and the judgment calls. Claude mapped the site, API, and traps before any code. I set the evidence rules, tested writes on a mock CRM, and then did one live update and one create before the rest. After each round I re-pulled the full CRM and diffed it to confirm nothing else changed.

## What I'd build next

Flag ownership changes as they happen instead of cleaning up after, keep review decisions in a hosted database so the daily job can run anywhere, and sync facility contacts, since 15 of the website's 35 administrators aren't on the matching CRM account.
