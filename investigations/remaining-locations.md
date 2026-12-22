# Remaining Locations: Investigation

Evidence read on Dec 22, 2026. Read-only: nothing in the CRM was changed.
Labels and rules are the same as in [hard-cases.md](hard-cases.md). These are recommendations, not decisions.

## Summary

| Group | Locations | Recommendation | Confidence |
|---|---|---|---|
| A. Clean matches (12) | Akron, Altoona, Defiance, Goshen, Kalamazoo, Maplewood, Marion, Meadville, New Carlisle, Saline, Toledo, Wooster | No change | High |
| B. Small name differences (4) | Sycamore Ridge, Ashland, Grove City, Dayton | Update the name to match the website | High on facility |
| C. Renamed facilities (3) | Chagrin Falls, Chesterton, Willow Creek | Rename, with the old name in a note | High; Willow Creek medium-high |
| D. Wrong or missing parent (3) | Lima, Findlay, Zanesville | Re-parent directly | High |
| E. No account (2) | Batavia, Carlisle | Create | High |

## Checks that apply to every location here

- **Match (seen):** each location in groups A to D has exactly one CRM account at its street address, city and state. Zip and care type agree on every one, and all are Active.
- **Care type:** Short-Term Rehabilitation & Nursing = Skilled Nursing, and Memory Support = Memory Care. Findlay offers two services and the CRM holds one, which counts as agreement.
- **Address style:** differences such as "St" and "Street" are ignored and not proposed as edits.
- **Phones and contacts:** mismatches are noted but not proposed as changes, because the brief's scraper covers only name, address and care offerings.

---

## A. Clean matches: no change

Name, address, care type and Bellhaven parent all agree. The last three columns show supporting evidence and billing.

| Location | Account | Phone matches | Administrator matches | Revenue / AR |
|---|---|---|---|---|
| [Bellhaven Terrace of Akron](https://analyst-assessment-production.up.railway.app/communities/bellhaven-terrace-of-akron) | `0019Y4J61ZBG4R00CD` | Yes | Yes | $101,000 / $9,000 |
| [Bellhaven Court of Altoona](https://analyst-assessment-production.up.railway.app/communities/bellhaven-court-of-altoona) | `0011D2P3CWSHMF81C8` | Yes | Yes | $61,000 / $0 |
| [Bellhaven of Defiance](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-defiance) | `001R4PXTUD9R6FNN8V` | No | Yes | $66,000 / $9,500 |
| [Bellhaven of Goshen](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-goshen) | `001JQER1RMYKNRLNME` | No | Yes | $121,000 / $0 |
| [Bellhaven of Kalamazoo](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-kalamazoo) | `001NSHWKQD0YJLPQ20` | Yes | Yes | $0 / $0 |
| [Bellhaven of Maplewood](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-maplewood) | `001L3LGR6W69J8DYYV` | Yes | Yes | $0 / $0 |
| [Bellhaven of Marion](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-marion) | `0015L38R1Z5947ZZP7` | No | Yes | $87,000 / $0 |
| [Bellhaven of Meadville](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-meadville) | `001KC1NG7EZDEKKA3T` | Yes | No | $87,000 / $1,000 |
| [Bellhaven of New Carlisle](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-new-carlisle) | `001AQGPZ5G5VRES536` | Yes | Yes | $156,000 / $0 |
| [Bellhaven of Saline](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-saline) | `001MVVAPY6U5TVYRC4` | Yes | No | $0 / $0 |
| [Bellhaven Woods of Toledo](https://analyst-assessment-production.up.railway.app/communities/bellhaven-woods-of-toledo) | `0014DHACE6WQU3RMM5` | Yes | Yes | $54,000 / $0 |
| [Bellhaven of Wooster](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-wooster) | `001W5G121A7SMRP58M` | Yes | No | $25,000 / $0 |

- **Best argument against:** an address match alone could hide a change of operator. But every one of these also matches the website on phone, administrator or both.
- **SOP:** not triggered. Akron, Defiance and Meadville have open AR, but they're already under Bellhaven.
- **Maplewood lookalike:** Maplewood Senior Care Center (`0019M1Z45PGV2DJ971`) is in the same city and zip, but at 431 Main St under Stonebridge, with a different care type. Leave it alone.
- **Unknown:** whether the CRM or the website is right where phones or administrators differ.

---

## B1. Sycamore Ridge: "of" or "at"

**Website:** Bellhaven at Sycamore Ridge, 7420 Sycamore Ridge Dr, Miamisburg, OH 45342. Assisted Living. Tom Bloom, (260) 365-6510. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-at-sycamore-ridge)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `00191H7JR16471SZ34` Bellhaven of Sycamore Ridge | 7420 Sycamore Ridge Dr, 45342 | Bellhaven | (419) 982-7764 | Ingrid Pruitt, Billing Coordinator; Sofia Castellano, Administrator | $0 / $0 |

- **Agrees (seen):** address, zip, care type and parent.
- **Conflicts (seen):** "of" in the CRM, "at" on the website. Phone and administrator also differ.
- **SOP:** not triggered. Parent is correct.
- **Best argument against:** neither phone nor administrator supports the match. But the address is exact, both names contain "Sycamore Ridge", and no other account is in Miamisburg.
- **Conclusion (inferred):** same facility, high confidence.
- **Unknown:** whether the administrator changed.
- **Would change:** `name` = Bellhaven at Sycamore Ridge.

## B2. Ashland: "Health Care Center" or "Healthcare Centre"

**Website:** Bellhaven Healthcare Centre of Ashland, 1631 Claremont Ave, Ashland, OH 44805. Short-Term Rehabilitation & Nursing. Carla Okafor, (517) 314-5115. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-healthcare-centre-of-ashland)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001RJ0D7Z5MAZN5HX5` Bellhaven Health Care Center of Ashland | 1631 Claremont Ave, 44805 | Bellhaven | (734) 319-7813 | Carla Okafor, Administrator | $0 / $0 |

- **Agrees (seen):** address, zip, care type, parent and administrator.
- **Conflicts (seen):** spelling of the name, and phone.
- **SOP:** not triggered. Parent is correct.
- **Best argument against:** the edit is cosmetic and doesn't affect who owns the facility.
- **Conclusion (inferred):** same facility, high confidence.
- **Unknown:** nothing that affects the decision.
- **Would change:** `name` = Bellhaven Healthcare Centre of Ashland.

## B3. Grove City: shortened name

**Website:** Bellhaven Rehabilitation & Nursing of Grove City, 3985 Broadway, Grove City, OH 43123. Short-Term Rehabilitation & Nursing. Marie Vogel, (614) 555-7729. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-rehabilitation-nursing-of-grove-city)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001TZCSTBZFM6K5BGN` Bellhaven Rehab and Nursing of Grove City | 3985 Broadway, 43123 | Bellhaven | (614) 555-7729 | Janet Krueger, Director of Nursing | $0 / $0 |

- **Agrees (seen):** address, zip, care type, parent and phone.
- **Conflicts (seen):** "Rehab and" in the CRM, "Rehabilitation &" on the website. The CRM has no administrator to compare.
- **SOP:** not triggered. Parent is correct.
- **Best argument against:** the edit is cosmetic.
- **Conclusion (inferred):** same facility, high confidence.
- **Unknown:** nothing that affects the decision.
- **Would change:** `name` = Bellhaven Rehabilitation & Nursing of Grove City.

## B4. Dayton: punctuation

**Website:** The Arbors at Bellhaven - Dayton, 2210 Salem Ave, Dayton, OH 45406. Memory Support. Ray Novak, (260) 254-7592. [Page](https://analyst-assessment-production.up.railway.app/communities/the-arbors-at-bellhaven-dayton)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `0010KJFP601YNTZVDA` Arbors at Bellhaven Dayton | 2210 Salem Ave, 45406 | Bellhaven | (216) 659-9837 | Dale Novak, Admissions Director; Ray Novak, Administrator | $0 / $0 |

- **Agrees (seen):** address, zip, care type, parent and administrator.
- **Conflicts (seen):** the website adds "The" and a dash. Phone also differs.
- **SOP:** not triggered. Parent is correct.
- **Best argument against:** this is the most cosmetic of the four, and the dash may be only website styling.
- **Conclusion (inferred):** same facility, high confidence.
- **Unknown:** nothing that affects the decision.
- **Would change:** `name` = The Arbors at Bellhaven - Dayton.

---

## C1. Chagrin Falls: was Riverbend Manor

**Website:** Bellhaven of Chagrin Falls, 150 River St, Chagrin Falls, OH 44022. Assisted Living. Dale Mabry, (231) 283-7448. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-chagrin-falls)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001RJU1X4NBWC1Q0G7` Riverbend Manor Care Center | 150 River St, 44022 | Bellhaven | (517) 457-9548 | Dale Mabry, Administrator | $0 / $0 |

- **Agrees (seen):** address, zip, care type, parent and administrator.
- **Conflicts (seen):** name and phone.
- **SOP:** not triggered. Parent is correct.
- **Best argument against:** a different name could mean a different facility. But the same administrator at the same address, already under Bellhaven, points to a rename.
- **Conclusion (inferred):** renamed facility, high confidence.
- **Unknown:** when it was renamed.
- **Would change:** `name` = Bellhaven of Chagrin Falls, plus the note "Formerly Riverbend Manor Care Center".

## C2. Chesterton: was Chesterton Senior Commons

**Website:** Bellhaven of Chesterton, 1250 NW Franklin Street, Chesterton, IN 46304. Short-Term Rehabilitation & Nursing. Karen Reyes, (216) 551-3978. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-chesterton)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `0013NUZQHQUEZ8DXEG` Chesterton Senior Commons | 1250 Northwest Franklin St, 46304 | Bellhaven | (216) 551-3978 | Karen Reyes, Administrator; Marie Barros, Director of Nursing | $0 / $0 |

- **Agrees (seen):** address, zip, care type, parent, phone and administrator.
- **Conflicts (seen):** name only.
- **SOP:** not triggered. Parent is correct.
- **Best argument against:** I found none of substance. Everything except the name agrees.
- **Conclusion (inferred):** renamed facility, high confidence.
- **Unknown:** when it was renamed.
- **Would change:** `name` = Bellhaven of Chesterton, plus the note "Formerly Chesterton Senior Commons".

## C3. Willow Creek: was Sunny Acres

**Website:** Bellhaven Willow Creek, 8060 Willow Creek Ln, Portage, MI 49024. Memory Support. Walt Mabry, (419) 394-5494. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-willow-creek)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `0017MN2JYAJBDS8WQZ` Sunny Acres Retirement Home | 8060 Willow Creek Lane, 49024 | Bellhaven | (216) 898-7925 | None | $0 / $0 |

- **Agrees (seen):** address, zip, care type and parent.
- **Conflicts (seen):** name and phone. The CRM has no contacts to compare.
- **SOP:** not triggered. Parent is correct.
- **Best argument against:** this is the weakest of the three renames, with no phone or administrator support. "Retirement Home" also sounds unlike a memory care community. But the CRM already lists it as Memory Care under Bellhaven, the new name matches its street (Willow Creek Lane), and no other account is in Portage.
- **Conclusion (inferred):** renamed facility, medium-high confidence.
- **Unknown:** when it was renamed.
- **Would change:** `name` = Bellhaven Willow Creek, plus the note "Formerly Sunny Acres Retirement Home".

---

## D1. Lima: under Harborview

**Website:** Bellhaven Crossings of Lima, 3115 N Cole St, Lima, OH 45801. Assisted Living. Tricia Fitch, (231) 539-3617. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-crossings-of-lima)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001LGFPBJY4N9MB6KL` Bellhaven Crossings of Lima | 3115 N Cole St, 45801 | Harborview | (734) 872-9575 | Nadia Sandoval, Administrator | $47,000 / $0 |

- **Agrees (seen):** name, address, zip and care type.
- **Conflicts (seen):** parent, phone and administrator.
- **SOP:** checked. It has revenue but no open AR, so it can be re-parented directly.
- **Best argument against:** the different phone and administrator could mean the CRM is out of date. That fits a facility that changed owners, and the website says Harborview's communities joined in 2025.
- **Conclusion (inferred):** belongs under Bellhaven, high confidence.
- **Unknown:** whether AR will still be zero when the change is applied, so it's checked again then.
- **Would change:** `parent_id` = `0015QAPLGS3FVYEEEM`.

## D2. Findlay: no parent

**Website:** Bellhaven Meadows of Findlay, 1800 N Blanchard St, Findlay, OH 45840. Assisted Living + Memory Support. Sam Pruitt, (231) 533-2969. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-meadows-of-findlay)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001UKEFGADQ8YCZ4YM` Bellhaven Meadows of Findlay | 1800 N Blanchard St, 45840 | None | (330) 975-2492 | Sam Pruitt, Administrator | $22,000 / $0 |

- **Agrees (seen):** name, address, zip, care type and administrator.
- **Conflicts (seen):** the parent is blank, and the phone differs.
- **SOP:** checked. It has revenue but no open AR, so it can be re-parented directly.
- **Best argument against:** it's missing from the website's community directory. But it has its own page, and the homepage announces it as new to Bellhaven this year.
- **Conclusion (inferred):** belongs under Bellhaven, high confidence.
- **Unknown:** who owned it before. AR is checked again when the change is applied.
- **Would change:** `parent_id` = `0015QAPLGS3FVYEEEM`.

## D3. Zanesville: under Cedar Trail, old name

**Website:** Bellhaven of Zanesville, 2680 Maple Ave, Zanesville, OH 43701. Short-Term Rehabilitation & Nursing. Dale Amato, (814) 599-2533. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-zanesville)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001H1JMVZWP46D5VUF` Cedar Trail of Zanesville | 2680 Maple Avenue, 43701 | Cedar Trail | (517) 817-8191 | Dale Amato, Administrator | $0 / $0 |

- **Agrees (seen):** address, zip, care type and administrator.
- **Conflicts (seen):** name, parent and phone.
- **SOP:** checked. Revenue and AR are both zero, so it can be re-parented directly.
- **Best argument against:** only "select" Cedar Trail communities joined Bellhaven. This one is on Bellhaven's site at the same address with the same administrator.
- **Conclusion (inferred):** acquired and renamed, high confidence.
- **Unknown:** nothing that affects the decision.
- **Would change:** as one proposal, `parent_id` = `0015QAPLGS3FVYEEEM`, `name` = Bellhaven of Zanesville, plus the note "Formerly Cedar Trail of Zanesville".

---

## E1. Batavia: no account

**Website:** Bellhaven of Batavia, 2000 Hospital Dr, Batavia, OH 45103. Short-Term Rehabilitation & Nursing. Elaine Lindqvist, (231) 698-3092. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-batavia)

- **CRM candidates (seen):** none. No account shares its street address, city, zip or phone, and none has "Batavia" in its name.
- **SOP:** not triggered. Nothing is moving.
- **Best argument against:** an account could exist under an unrelated name and wrong address. Nothing in the CRM points to one.
- **Conclusion (inferred):** missing from the CRM, high confidence.
- **Unknown:** nothing that affects the decision.
- **Would change:** create Bellhaven of Batavia with the website's address, Skilled Nursing, Active, under Bellhaven.

## E2. Carlisle, PA: no account, and a lookalike

**Website:** Bellhaven of Carlisle, 640 Walnut Bottom Rd, Carlisle, PA 17015. Short-Term Rehabilitation & Nursing. Ken Ashby, (260) 386-7765. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-carlisle)

- **CRM candidates (seen):** one lookalike, Bellhaven of New Carlisle (`001AQGPZ5G5VRES536`), 875 Elm St, New Carlisle, **OH** 45344.
- **Agrees (seen):** "Carlisle" in the name, care type and Bellhaven parent.
- **Conflicts (seen):** street, city, state, zip, phone and administrator.
- **SOP:** not triggered. Nothing is moving.
- **Best argument against:** the names are close enough to fool a name match. But the website lists both as separate communities, and the Ohio account already matches the Ohio one.
- **Conclusion (inferred):** missing from the CRM, high confidence.
- **Unknown:** nothing that affects the decision.
- **Would change:** create Bellhaven of Carlisle with the website's address, Skilled Nursing, Active, under Bellhaven. Leave New Carlisle alone.

---

## Decisions needed

1. **Small name differences (B1 to B4):** update all four to the website's spelling, or leave them? I recommend updating: it's how the operator names them, and nothing is lost.
2. **"Formerly" notes:** keep the old name in a note when a facility is renamed? I recommend yes, so reps can still search for the old name's history. This would also add one to Kettering.
