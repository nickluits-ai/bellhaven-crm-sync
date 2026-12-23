# Writeup

**Result:** all 35 Bellhaven locations now have exactly one active account under Bellhaven in the CRM. The pipeline proposed 29 changes, and I reviewed and applied all 29. Running it again proposes nothing new.

## Matching approach

I match on address, not name. Facilities get renamed when they're sold, but the building stays put. For example, "Riverbend Manor Care Center" is now Bellhaven of Chagrin Falls at the same address.

- **Address match:** street, city and state must agree after normalizing abbreviations. Zip, phone and administrator don't decide the match, so Portsmouth still matched despite a swapped zip.
- **Fallback:** the same name in the same city, if only one account fits. This caught Ashtabula, which had a PO box instead of a street address.
- **Similar names are shown, never trusted.** Carlisle, PA and New Carlisle, OH are different places, and the CRM's Amberly Manor is in Colorado.
- **The website isn't complete either.** Findlay is missing from its directory and only linked from the homepage, so the scraper reads both and checks its total.

**SOP:** Marietta and Tiffin had revenue and open AR, so I created new accounts and linked the old ones without moving them. Lima and Findlay had revenue but no open AR, so I moved them directly.

## Judgment calls

- **Sandusky (assumption):** it's off Bellhaven's site, and Millstone has an account at the same address. I read that as a sale, but no source says so. It has revenue and open AR, so I only linked it to Millstone's account, which already existed. **I'd ask billing or the account owner** who gets the invoices now. If it wasn't sold, I'd remove the link.
- **Kettering:** three accounts at one address tied on evidence. I kept the Harborview one, because the website says the whole Harborview family joined Bellhaven but only "select" Cedar Trail communities did. None had billing or contacts, so little is lost if that's wrong.
- **Alliance and Coldwater:** they're off the site, and nothing shows why. I marked them Needs Review, because missing from a website doesn't prove a facility closed. **I'd ask the rep** to call them.
- **Dayton:** the only difference is "The" and a dash. It's clearly the same facility, so the name change is cosmetic. I rejected it in the video to show how a rejection works, then reopened and applied it so the CRM matches the website.

## How I used AI

I used Claude Code to investigate the data and write the code. There are no AI calls in the pipeline: the matching is fixed rules, so the same data always gives the same answer.

- **Rules came first.** Before any code, I had it write down what evidence each kind of change needs. Each hard case also had to include the best argument against its own conclusion.
- **I made the calls that evidence couldn't settle:** Kettering, Sandusky, and Alliance and Coldwater.
- **We tested before trusting it.** Writes ran against a fake CRM first, including failed writes and lost replies. On the real CRM I applied one zip fix, then one new account, and had every record compared with a saved copy before doing the rest.

I had already applied Lima and Dayton, then put both back to their old values so the video could show a real review. Both are applied again now, and the write log records every step.

## What I'd build next

1. **Catch ownership changes early.** This cleans up after a sale. I'd compare each day's website with the day before, so a facility that appears, disappears or changes name alerts the account owner that day.
2. **Cover more operators.** The rules work from an operator's website and parent account, but Bellhaven's details are currently written into the code. Comparing operators would also show when a facility leaves one and joins another, which would settle cases like Sandusky.
3. **Notice when a fix is undone.** Decided changes are never proposed again, so if someone reverses one in the CRM, the tool stays quiet. I'd show those separately.
4. **Shared storage for decisions,** so the daily job can run live and more than one person can review. The daily schedule is configured in `.github/workflows/daily.yml` but switched off, because GitHub's machines start empty and would forget every decision.

## Time

About 2.75 hours hands-on. I fitted it in around other work, so it was spread out over a longer stretch. The 2.75 hours is the time I spent on it myself, not the time Claude Code was running while I did other things.
