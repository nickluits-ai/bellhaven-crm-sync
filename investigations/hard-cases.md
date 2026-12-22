# Hard Cases: Investigation

Evidence read on Dec 22, 2026. Read-only: nothing in the CRM was changed.
These are recommendations for review, not decisions.

**Labels:** *Seen* = read directly in a source. *Inferred* = my conclusion from what was seen. *Unknown* = no source answers it.

## Summary

| # | Facility | Recommendation | Confidence | Your call? |
|---|---|---|---|---|
| 1 | Owosso | Duplicate: keep `ZTRE6` | High | Approve |
| 2 | Monroe | Two duplicates: keep `GG1S5` | High on facility, medium on duplicate | Review |
| 3 | Port Clinton, Erie | One duplicate each: keep the Bellhaven accounts | High | Approve |
| 4 | Kettering | Keep one, re-parent and rename it; two duplicates | High on facility, low on which to keep | Decided: accepted |
| 5 | Sandusky | Link the old account to Millstone's | Medium | Decided: accepted |
| 6 | Marietta, Tiffin | SOP: new accounts under Bellhaven | High | Approve |
| 7 | Ashtabula | Replace PO Box with street address | High on facility, medium on the edit | Review |
| 8 | Portsmouth | Correct the zip | High | Approve |
| 9 | Alliance, Coldwater | Needs Review with a note | High that they're off the site; cause unknown | Decided: accepted |
| 10 | Union Square | Create; leave the lookalike alone | Medium-high | Review |
| 11 | Amberly Manor | Create; leave the lookalike alone | High | Approve |

## Checks that apply to every case

- **Shared addresses:** after normalizing abbreviations, exactly six addresses in the CRM have more than one account: Monroe, Erie, Owosso, Port Clinton, Sandusky and Kettering. All six are covered here.
- **Website:** all 35 detail pages, the homepage and the About page were read in full. No detail page mentions a former name, sale or closure.
- **Ownership context (seen, About page):** Bellhaven welcomed "the Harborview Care Group family of communities" in 2025 and "select communities" from Cedar Trail in 2026.
- **Dates don't help:** every account has the same `updated_at` time, so none can be called older or newer.
- **Phone or administrator mismatches are weak evidence.** They also occur on solid address matches, such as Lima.

---

## 1. Owosso: duplicate

**Website:** Bellhaven of Owosso, 1120 W Main St, Owosso, MI 48867. Assisted Living. Gloria Lambert, (734) 503-1363. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-owosso)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001EGU7BMJ942ZTRE6` Bellhaven of Owosso | 1120 W Main St | Bellhaven | (734) 503-1363 | Gloria Lambert, Administrator | 0 / 0 |
| `001QU150PM4Z15UA71` Bellhaven of Owosso | 1120 West Main Street | Bellhaven | (330) 383-5991 | Tricia Lindqvist, Admissions Director | 0 / 0 |

- **Agrees (seen):** name, address, parent and care type are the same on both.
- **Conflicts (seen):** phone and contact differ. Only `ZTRE6` matches the website on both.
- **SOP:** not triggered. No parent change.
- **Best argument against:** two accounts could represent two departments or buildings. The website lists only one Owosso community, at one address.
- **Conclusion (inferred):** duplicate, high confidence.
- **Unknown:** whether Tricia Lindqvist still works there. Her contact record stays on the losing account.
- **Would change:** on `5UA71`, `duplicate_of_account` = `001EGU7BMJ942ZTRE6`, `status` = Inactive, plus a note.

## 2. Monroe: two duplicates

**Website:** Bellhaven Gardens of Monroe, 750 Stewart Rd, Monroe, MI 48162. Assisted Living. Phil Mabry, (814) 412-2218. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-gardens-of-monroe)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001U1750VLVJAGG1S5` Bellhaven Gardens of Monroe | 750 Stewart Rd | Bellhaven | (814) 291-2902 | Elaine Vogel, Billing Coordinator | 0 / 0 |
| `0011AB44D05WLA9HTX` Cedar Trail of Monroe | 750 Stewart Road | Cedar Trail | (216) 748-7799 | None | 0 / 0 |
| `00159PL81N38KM4FHM` Monroe Gardens Care Center | 750 Stewart Rd | Harborview | (330) 501-4496 | None | 0 / 0 |

- **Agrees (seen):** address, zip and care type on all three. `GG1S5` also has the exact website name and correct parent.
- **Conflicts (seen):** no account matches the website's phone or administrator.
- **SOP:** not triggered. The surviving account isn't moving, and none has billing.
- **Best argument against:** three operators at one address could be an ownership history rather than duplicate entry. With no billing on the older names, there is nothing the SOP needs preserved, and only one facility exists on the website.
- **Conclusion (inferred):** one facility with leftover accounts under earlier names.
- **Unknown:** how a facility came to have both a Harborview and a Cedar Trail account.
- **Would change:** on `A9HTX` and `4FHM`, `duplicate_of_account` = `001U1750VLVJAGG1S5`, `status` = Inactive, plus a note. Parents stay as they are.

## 3. Port Clinton and Erie: one duplicate each

**Website:**
- Bellhaven of Port Clinton, 1420 Harbor Point Dr, Port Clinton, OH 43452. Short-Term Rehabilitation & Nursing. Brenda Whitfield, (330) 733-6423. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-port-clinton)
- Bellhaven Shores of Erie, 4930 W Lake Rd, Erie, PA 16505. Assisted Living + Memory Support. Angela Quinn, (614) 792-9343. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-shores-of-erie)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001UELXDAKFRKB8932` Bellhaven of Port Clinton | 1420 Harbor Point Dr | Bellhaven | (614) 512-8712 | Brenda Whitfield, Administrator; Angela McAllister, Director of Nursing | 0 / 0 |
| `001JD2MWRA74LTSN24` Harborview Nursing & Rehab of Port Clinton | 1420 Harbor Point Drive | Harborview | (216) 314-1338 | None | 0 / 0 |
| `001CVBBCSDM7YHN220` Bellhaven Shores of Erie | 4930 W Lake Rd | Bellhaven | (419) 495-1741 | Angela Quinn, Administrator | 0 / 0 |
| `001BLYF02K97SZLZHH` Harborview Shores of Erie | 4930 West Lake Road | Harborview | (517) 775-8456 | None | 0 / 0 |

- **Agrees (seen):** address, zip and care type within each pair. Both Bellhaven accounts have the exact website name and current administrator.
- **Conflicts (seen):** no account matches the website's phone.
- **SOP:** not triggered. The surviving accounts aren't moving, and none has billing.
- **Best argument against:** these could be ownership changes, so the CHOW field might fit better. The SOP uses that field only to preserve accounts with revenue and open AR, and these have neither.
- **Conclusion (inferred):** Harborview-era leftovers, consistent with the 2025 deal. High confidence.
- **Unknown:** nothing that affects the decision.
- **Would change:** on `TSN24`, `duplicate_of_account` = `001UELXDAKFRKB8932`. On `LZHH`, `duplicate_of_account` = `001CVBBCSDM7YHN220`. Both become Inactive with a note.

## 4. Kettering: which account survives?

**Website:** Bellhaven of Kettering, 3313 Wilmington Pike, Kettering, OH 45429. Short-Term Rehabilitation & Nursing. Priya Ashby, (231) 269-5449. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-kettering)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001WR41PYNWXCAE2X4` Kettering Care Centre | 3313 Wilmington Pike | Harborview | (419) 600-2603 | None | 0 / 0 |
| `0016KTS1UAWBRXS09J` Kettering Nursing & Rehabilitation | 3313 Wilmington Pike | None | (216) 345-3441 | None | 0 / 0 |
| `001B7XZAA3AFALS9GP` Kettering Senior Campus | 3313 Wilmington Pk | Cedar Trail | (517) 646-8751 | None | 0 / 0 |

- **Agrees (seen):** address, zip and care type (Skilled Nursing) on all three.
- **Conflicts (seen):** none has the Bellhaven name or parent, or the website's phone or administrator.
- **SOP:** not triggered. Revenue and AR are 0 on all three, so the survivor can be re-parented directly.
- **Survivor rule result:** a tie. There is no billing, Bellhaven parent, close name or contact to separate them.
- **Recommended tie-break:** keep `AE2X4`. The website says the Harborview "family" joined, but only "select" Cedar Trail communities, so Harborview is the slightly better-supported origin.
- **Best argument against:** that is thin evidence. The Cedar Trail account could just as well be the most recent one, since that deal came later.
- **Conclusion (inferred):** one facility, high confidence. Which account to keep is a judgment call, with little at stake: no billing or contacts are lost either way.
- **Unknown:** which operator Bellhaven actually acquired it from.
- **Would change:**
  - On `AE2X4`: `parent_id` = `0015QAPLGS3FVYEEEM`, `name` = Bellhaven of Kettering.
  - On `XS09J` and `S9GP`: `duplicate_of_account` = `001WR41PYNWXCAE2X4`, `status` = Inactive, plus a note.

## 5. Sandusky: likely sold to Millstone

**Website:** not listed. "Sandusky" appears on no page, and `/communities/bellhaven-of-sandusky` returns a 404.

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001SXSF4ELF0Z2LGDM` Bellhaven of Sandusky | 2715 Columbus Ave, 44870 | Bellhaven | (260) 212-1086 | Frank Dietz, Director of Nursing (Bellhaven email) | $130,000 / $5,200 |
| `0017JP8Z1UQ763BVK3` Millstone Care of Sandusky | 2715 Columbus Ave, 44870 | Millstone | (614) 307-3608 | None | 0 / 0 |

- **Agrees (seen):** address, zip and care type.
- **Conflicts (seen):** name, parent and phone.
- **SOP:** triggered if the facility changed owners. Revenue and AR are both above zero, so the old account must be left as it is.
- **Best argument against:** no source states a sale. Millstone could be the *previous* owner, or its account could be an error. Against that, Bellhaven's current site omits the facility, and both accounts are Active.
- **Conclusion (inferred):** change of ownership from Bellhaven to Millstone. Medium confidence.
- **Unknown:** whether and when a sale happened.
- **Would change:** on `LGDM`, `chow_current_account` = `0017JP8Z1UQ763BVK3`, and nothing else. The SOP's "new account" already exists, so creating another would make a duplicate.
- **Why no note or status change:** the SOP says to leave the old account exactly as it is. The reasoning can live in the review app instead.
- **Side effect:** the account stays Active under Bellhaven, so the pipeline must treat a filled CHOW link as resolved and not flag it again.

## 6. Marietta and Tiffin: SOP cases

**Website:**
- Bellhaven of Marietta, 805 Colegate Dr, Marietta, OH 45750. Short-Term Rehabilitation & Nursing. Rosa Dietz, (614) 337-1967. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-marietta)
- Bellhaven of Tiffin, 45 St Lawrence Dr, Tiffin, OH 44883. Short-Term Rehabilitation & Nursing. Walt Osei, (260) 589-2589. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-tiffin)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001A34WFSUYHCRBLFT` Bellhaven of Marietta | 805 Colegate Drive | Cedar Trail | (419) 353-5019 | None | $51,250 / $3,800 |
| `001U6RW32TY0WSXZZB` Bellhaven of Tiffin | 45 St Lawrence Dr | Cedar Trail | (614) 829-9278 | None | $84,000 / $12,400 |

- **Agrees (seen):** name, address, zip and care type on both.
- **Conflicts (seen):** parent and phone.
- **SOP:** triggered on both. Revenue and AR are above zero, so neither can be re-parented.
- **Best argument against:** the Cedar Trail parent could be right if the website were wrong. But both are on Bellhaven's current site under Bellhaven names, and the About page confirms that some Cedar Trail communities joined in 2026.
- **Conclusion (inferred):** both now belong to Bellhaven. High confidence.
- **Unknown:** nothing that affects the decision.
- **Would change, for each:**
  1. Create a new account with the website's name and address, Skilled Nursing, Active, and `parent_id` = `0015QAPLGS3FVYEEEM`.
  2. On the old account, set `chow_current_account` to the new account's id, and nothing else.
- **Side effect:** two accounts will then share each address on purpose. The pipeline must not flag them as duplicates.

## 7. Ashtabula: PO Box instead of street address

**Website:** Bellhaven of Ashtabula, 3156 W Prospect Rd, Ashtabula, OH 44004. Short-Term Rehabilitation & Nursing. Ned Green, (260) 440-4975. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-ashtabula)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001NXP9X46CWEPSLSV` Bellhaven of Ashtabula | PO Box 517, 44004 | Bellhaven | (260) 440-4975 | Ned Green, Administrator; Marie Bianchi, Director of Nursing | 0 / 0 |

- **Agrees (seen):** name, city, zip, care type, phone and administrator. No other Ashtabula account exists.
- **Conflicts (seen):** street address only.
- **SOP:** not triggered. Parent is correct.
- **Best argument against the edit:** the field is called `billing_street`, and a PO Box can be a valid billing address. Overwriting it could lose something real.
- **Conclusion (inferred):** same facility, high confidence. The edit is reasonable because every other facility in the CRM uses a street address in this field.
- **Unknown:** whether mail or invoices still go to the PO Box.
- **Would change:** `billing_street` = 3156 W Prospect Rd, plus a note recording "PO Box 517" so it isn't lost.

## 8. Portsmouth: zip typo

**Website:** Bellhaven of Portsmouth, 2222 Gallia St, Portsmouth, OH 45662. Short-Term Rehabilitation & Nursing. Tanya Quinn, (330) 431-2495. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-of-portsmouth)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001CF3LDWVRGL09P4F` Bellhaven of Portsmouth | 2222 Gallia St, 45626 | Bellhaven | (330) 431-2495 | Tanya Quinn, Administrator | 0 / 0 |

- **Agrees (seen):** name, street, city, state, care type, phone and administrator.
- **Conflicts (seen):** zip, 45626 against 45662. The last two digits are swapped.
- **SOP:** not triggered. Parent is correct.
- **Best argument against:** the website could have the typo. I didn't check the zip against a postal source.
- **Conclusion (inferred):** CRM typo, high confidence.
- **Unknown:** nothing that affects the match.
- **Would change:** `billing_zip` = 45662.

## 9. Alliance and Coldwater: off the website, cause unknown

**Website:** neither is listed. Neither city appears on any page, and their likely page addresses return a 404. No website location uses either street address, so they weren't simply renamed in place.

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `00116ETS45BL7DTQP7` Bellhaven Care Center of Alliance | 1785 Freshley Ave, Alliance, OH 44601 | Bellhaven | (734) 358-4538 | None | 0 / 0 |
| `0016PVXH4B25HWR7QE` Bellhaven of Coldwater | 90 N Michigan Ave, Coldwater, MI 49036 | Bellhaven | (814) 581-1138 | None | 0 / 0 |

- **Agrees (seen):** both have Bellhaven names and the Bellhaven parent.
- **Conflicts (seen):** neither is on Bellhaven's current website.
- **SOP:** not triggered. There's no known new parent and no billing.
- **Best argument for Inactive instead:** no website page, billing or contacts suggests they're gone. But Meadville and Sunny Acres also have no contacts and *are* on the site, so missing contacts proves little.
- **Conclusion (seen):** both are off the site. Whether they closed, were sold or were left out is unknown.
- **Unknown:** what happened to either facility.
- **Would change:** `status` = Needs Review, plus a note saying it isn't on Bellhaven's website as of Dec 22, 2026, and ownership needs confirming. The parent stays, since nothing supports a different one.

## 10. Union Square: a nearby lookalike

**Website:** Bellhaven at Union Square, 118 Union Square Dr, New Albany, OH 43054. Assisted Living. Phil Holloway, (330) 519-9639. [Page](https://analyst-assessment-production.up.railway.app/communities/bellhaven-at-union-square)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `001GNU41AVXZRLLJ9P` Union Square Senior Living | 240 Market St, 43054 | Juniper Point | (260) 782-4620 | Dale Croft, Administrator | 0 / 0 |

- **Agrees (seen):** city, state, zip, care type and the words "Union Square".
- **Conflicts (seen):** street, parent, phone and administrator.
- **SOP:** not triggered. Nothing is moving.
- **Best argument against:** it could be the same community after a move or sale. Nothing links Juniper Point to Bellhaven: the About page names only Harborview and Cedar Trail.
- **Conclusion (inferred):** different facility. Medium-high confidence.
- **Unknown:** whether the two have any connection.
- **Would change:** create Bellhaven at Union Square with the website's address, Assisted Living, Active, under Bellhaven. Leave `LJ9P` alone.

## 11. Amberly Manor: same name, different state

**Website:** Amberly Manor, 4390 Darrow Rd, Hudson, OH 44236. Assisted Living. Tom Trent, (330) 228-4392. [Page](https://analyst-assessment-production.up.railway.app/communities/amberly-manor)

| Account | Address | Parent | Phone | Contact | Revenue / AR |
|---|---|---|---|---|---|
| `0015D74ZLRY810RGY5` Amberly Manor | 918 S Nevada Ave, Colorado Springs, CO 80903 | Juniper Point | (734) 358-9267 | Ned Duval, Administrator | 0 / 0 |

- **Agrees (seen):** name and care type.
- **Conflicts (seen):** street, city, state, zip, parent, phone and administrator.
- **SOP:** not triggered. Nothing is moving.
- **Best argument against:** the names are identical. But the CRM has no account in Hudson or zip 44236, and Bellhaven says it operates only in Ohio, Michigan, Indiana and Pennsylvania.
- **Conclusion (inferred):** different facility, high confidence.
- **Unknown:** nothing that affects the decision.
- **Would change:** create Amberly Manor with the website's address, Assisted Living, Active, under Bellhaven. Leave `RGY5` alone.

---

## Decisions made (Dec 22, 2026)

Nick accepted all three recommendations. Each change still needs approval in the review app before it's written.

1. **Kettering:** keep `AE2X4` (Harborview).
2. **Sandusky:** set only the CHOW link to Millstone's account.
3. **Alliance and Coldwater:** Needs Review with a note.

## Not covered yet

- The 16 matched locations, including four name differences: Sycamore Ridge, Ashland, Grove City and Dayton.
- Renames: Chagrin Falls, Willow Creek and Chesterton.
- Direct re-parents: Lima, Findlay and Zanesville.
- Simple creates: Batavia and Carlisle. Neither has a CRM account with the same address, city, zip or phone.
