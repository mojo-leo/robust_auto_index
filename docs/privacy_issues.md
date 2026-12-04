# Licence and privacy issues

This page explains what contributors agree to when they submit a report, which data
must never be submitted, which engine details are safe to share, and how the automated
privacy check works. It is not legal advice.

## CC BY-SA 4.0 explained

All reports in this repository are released under the Creative Commons Attribution-
ShareAlike 4.0 International licence (CC BY-SA 4.0). The full text is at
<https://creativecommons.org/licenses/by-sa/4.0/>. This section is a plain-language
summary, not legal advice, and the licence text prevails.

### What contributors grant

By submitting a report, you allow anyone to copy it, redistribute it, and adapt it
(mix, transform, build upon it) for any purpose, including commercial use. Anyone
means anyone: other websites, researchers, car dealers and companies may reuse the data.

### Conditions for reusers

- Attribution: reusers must credit the contributors, link to the licence and say
  whether they changed the data.
- Share-alike: if they remix or build upon the data, they must distribute their
  contribution under the same licence (or a compatible one).
- Indicate changes: modified versions must be marked as modified.
- No additional restrictions: reusers may not add legal terms or technical measures
  that prevent others from doing what the licence allows.

### Irrevocability

The licence cannot be withdrawn. If you change your mind, the maintainers can remove
your report from this repository and the website, but copies already downloaded or
redistributed by others remain licensed. Think before you submit.

### How attribution works in this project

Each entry carries an `issue` number. The GitHub issue shows the submitter's GitHub
username, which is the attribution. Reusers may satisfy the attribution condition by
crediting "robust_auto_index contributors" and linking to
<https://github.com/mojo-leo/robust_auto_index>, which lets readers find the
individual issues. Your username is public on the issue, and the issue is public.

### What the checkbox means

The issue form contains a checkbox saying you accept CC BY-SA 4.0. Ticking it means
that you wrote the description yourself (or have the right to share it), that you
license your contribution under CC BY-SA 4.0 on the terms above, and that you
understand the licence is irrevocable for copies already distributed. Do not copy
text from forums, workshop reports or other websites, because you cannot license
what you do not own.

### Facts, descriptions and databases

Single facts, such as "the car had 120,000 km", may not be protected by copyright in
many jurisdictions. Your written description, and the selection and arrangement of
the whole collection, can be. In the European Union, the database as a whole may
also be protected by the sui generis database right (Directive 96/9/EC), which
protects the substantial investment in collecting and presenting data. CC BY-SA 4.0
covers these rights too: it licenses copyright and sui generis database rights. The
practical effect is that the whole dataset stays open and share-alike, whether or not
individual facts are copyrightable.

## Privacy issues

### Why this matters

Under the GDPR, information about a vehicle is personal data when it can be linked to
an identifiable person. A licence plate, or a VIN combined with a vehicle register,
leads to the owner. An owner name, an address, or an exact date and place of a
purchase or repair can also single out a person. Because GitHub issues are public
and the data is released under an irrevocable open licence, the safest approach is
to never collect such data in the first place.

#### Risks of collecting used-car data in a public git repository

A git repository combined with public issues is a poor place to hold anything that
may later have to be deleted. The risks fall on contributors, on third parties named
in a report, and on the maintainers.

Permanence and copies:

- Git history keeps every committed version. Removing a line from the YAML file in a
  new commit does not remove it from earlier commits. Real removal needs a history
  rewrite (for example with `git filter-repo`) and a force push, and even then
  existing clones and forks keep the old data.
- Issues are copied outside GitHub soon after they are posted: search engine
  caches, the Internet Archive, GH Archive (which records public GitHub events,
  including issue bodies), Software Heritage (which archives public repositories),
  and datasets scraped for machine learning. Deleting the issue does not reach
  these copies.
- The issue edit history stays visible until the issue is deleted (see
  [Edit history and what maintainers do](#edit-history-and-what-maintainers-do)).

Linking a report to a person:

- The GitHub username is public, and many users have their real name, employer,
  town or personal website on their profile. A report then tells the world which
  car this person owned, when they sold it, for how much, and which defect it had.
- Fields that look harmless (model, colour, region, first registration, mileage,
  year sold) can single out a car when combined (see
  [Re-identification from combined fields](#re-identification-from-combined-fields)).
- The buyer of the car may recognise it. A report such as "sold because the
  injectors leaked" can contradict what the seller told the buyer. In many
  countries a seller who hides a known defect can be liable even for a private sale
  "as is" (for example arglistiges Verschweigen in Germany, vice caché in France).
  The public report then becomes evidence against the contributor. Contributors
  should only report what they also disclosed at the sale, or keep the description
  general enough that the car cannot be recognised.

Third parties:

- Descriptions often name a dealer, a garage or a mechanic, sometimes with
  accusations ("the garage in X cheated me"). This is personal data when a person
  can be identified, and it can lead to defamation or unfair competition claims. In
  Germany such claims often arrive as a formal warning letter (Abmahnung) with costs.
  Maintainers should remove the names of businesses and people from descriptions
  before merging, and keep statements about facts that can be verified.
- Statements about manufacturers are usually protected as opinion or as true facts,
  but an index that ranks models can attract objections. The method and its limits
  must be documented on the website.

Maintainers' obligations:

- Whoever decides to collect and publish the reports is, for any personal data in
  them, a controller under the GDPR (Article 4(7)). Publishing to an unlimited
  audience on the internet is not covered by the household exemption (Court of
  Justice of the EU, Lindqvist, C-101/01). Controllers must have a legal basis,
  inform data subjects (Article 13), and honour erasure requests (Article 17).
- An erasure request can be met in the current YAML file and on the website, but
  not in old commits, forks and copies, unless the history is rewritten. This is the
  main reason to keep personal data out of the repository rather than to remove it
  afterwards.
- GitHub is the hosting provider of the issues, and GitHub's own terms and its
  sensitive data removal process apply to them. The maintainers are responsible for
  what they copy into the YAML file and the website.

Data quality and abuse:

- Reports are anonymous in practice and cannot be verified. Fake reports, reports
  written by dealers or by fans of a brand, and coordinated campaigns can bias the
  index. The rate limit of one issue per account per 12 months reduces this, but
  new accounts are free.
- Spam and links to unrelated sites are common in public issue trackers.
- The licence allows commercial reuse. Dealers, data brokers and price comparison
  sites may use the data, and the project cannot prevent it.

#### Is the licence checkbox enough?

For the licence, mostly yes. For privacy, no. The two questions are separate.

Licence. A copyright licence needs no signature, and CC licences are routinely
granted by a statement or a click. A required checkbox, ticked by the author, on a
form that states the licence and links to it, is a clear expression of intent and is
better than relying on GitHub's terms alone (GitHub's Terms of Service, section D.6,
apply the repository licence to contributions, but this repository has separate
licences for code and data, and an issue is not obviously a contribution to a
directory). Weak points:

- The submitter can only license text they wrote. Text copied from a forum or a
  workshop report is not covered (see
  [What the checkbox means](#what-the-checkbox-means)).
- Blank issues are enabled in `.github/ISSUE_TEMPLATE/config.yml`, and issues can be
  created through the API. Such issues do not carry the checkbox. Maintainers
  should only import reports created from the form with both boxes ticked.
- The issue body, including the ticked boxes, can be edited after submission, and
  comments by other users are not covered by the submitter's checkbox. Maintainers
  should import only the issue body, and the import commit records which version was
  used.
- A minor may lack the capacity to grant a licence in some jurisdictions. GitHub
  requires users to be at least 13, so minors can submit.
- Contributors may not grasp what "irrevocable" means in practice. The form and this
  page state it explicitly.

Privacy. The checkbox cannot serve as GDPR consent, for three reasons:

- Consent under the GDPR must be revocable at any time (Article 7(3)). A licence
  that cannot be withdrawn cannot carry consent that must be withdrawable.
- CC BY-SA 4.0 itself says that it does not license privacy, publicity or other
  personality rights (section 2(b)(1)). The licence covers the text, not the
  personal data inside it.
- The submitter cannot consent for others: a co-owner, a family member, the buyer,
  or a mechanic named in the description.

The second checkbox ("My report contains no licence plate, no VIN and no personal
data") is a self-declaration. It reminds the submitter of the rules and shows that
the project took care, but it does not make a report compliant. The sound approach
is data minimisation: design the form so that it does not ask for personal data,
check every report automatically and manually, remove what slips through, and treat
the GitHub username, which GitHub publishes anyway, as the only personal data that
the project keeps. A deletion request is honoured whatever the licence says.

### What to expect: experience from car forums

Car forums and public issue trackers have years of experience with user-submitted
reports. The estimates below are rough guesses drawn from that experience, not
measurements, and are given per 100 reports to help maintainers plan the review
workload.

| What happens | Rough frequency | Consequence | Mitigation |
| --- | --- | --- | --- |
| Photo with a readable licence plate, often from a parking lot or a workshop | Several per 100 reports with photos | Owner identifiable | Ask for edit, delete and re-create the issue if needed |
| Photo or scan of the registration document, to answer "which engine do I have?" | 1 to 3 per 100 | Plate, VIN, name and address exposed | Delete the issue at once |
| VIN typed in the text, to "prove" the model or year | 1 to 5 per 100 | Car traceable | Automated check, delete and re-create |
| Signature with name and town, or a phone number for "questions" | 1 to 5 per 100 | Personal data | Automated check for phone and e-mail, manual review for names |
| Dealer or garage named with accusations | 5 to 15 per 100 | Defamation risk, removal requests | Redact names before merging |
| Text copied from a forum, a test report or a recall notice | A few per 100 | Copyright problem | Ask for an own summary, link to the source instead |
| Unusual formats (230.000 km, 230k, 05/12, model years instead of registration) | 10 to 30 per 100 | Format check fails | Format check comment, maintainer fixes obvious cases |
| Off-topic comments, brand arguments, advice threads under a report | Common on popular models | Noise, personal data in comments | Lock the issue after import |
| Request to delete the report, often after a dispute or a change of mind | 1 to 2 per 100 per year | Removal work, data remains in history | Removal process above |
| Account deleted later, issue shows "ghost" as author | A few per 100 over the years | Attribution lost | Credit "robust_auto_index contributors" |
| Fake or promotional reports, spam with links | Rare at first, rising with visibility | Biased index | Rate limit, review, outlier checks |

Forum operators report that most privacy incidents are not malicious. People post
the plate or the registration document because they want help, and they forget that
the post is public and permanent. People also remove data much less often than they
post it: a forum thread with a visible plate usually stays online for years. For this
project, the most likely problems are therefore a steady trickle of photos and
documents with personal data, and descriptions that name dealers or garages, rather
than deliberate abuse. Both need a human to look at every report before it is merged,
and the review effort grows with the number of reports.

### What you must not submit

| Data | Why |
| --- | --- |
| Licence plate (Kennzeichen, plaque d'immatriculation, targa, matricula, kenteken) | Directly identifies the owner through registers |
| VIN / FIN / chassis number (17 characters) | Unique to one car; can be traced to owner and history |
| Names of owners, mechanics, dealers' staff | Personal data |
| Postal addresses, house numbers | Personal data |
| Phone numbers, e-mail addresses | Personal data |
| Photos or scans of registration documents (Zulassungsbescheinigung, carte grise, libretto, permiso de circulación, kentekenbewijs) | Show owner data, VIN and plate |
| Invoice numbers, order numbers, dealer customer numbers | Link to a person and a business record |
| Exact purchase or sale date together with a place | Allows re-identification |

The licence plate rule is strict: do not write it, not even partly, and do not
include it in images. An automated check (see below) scans every issue for plates,
VINs, e-mail addresses and phone numbers. When it finds something that looks like
one, a workflow posts a comment asking you to edit the issue and adds the label
`privacy-check`. This is a warning, not a block.

### Photos

Photos are welcome only if they show the defect. Before uploading, check for plates,
faces, house numbers, street signs and documents lying on the seat. Photos from
phones often contain EXIF metadata with the GPS position and the time of capture;
remove it or take a screenshot instead. The checks do not read images, so you are
responsible for what the picture shows.

### Re-identification from combined fields

Fields that are harmless alone can identify a car when combined. A rare model, a
unusual colour, a small town and an exact date can point to one vehicle that
neighbours or a garage can recognise. Recommendations:

- The first registration and the sale may be exact dates (`2017-05-23`). If your
  model is rare, give only the years: an exact date and a rare model can single out
  one car. An exact sale date also helps the buyer recognise the car, so give only
  the year of the sale unless the exact date matters for the report.
- Give a region or country, not the town.
- Round the mileage to the nearest 1,000 km if you wish. Exact odometer values
  are acceptable on their own, but not together with an exact date.
- Do not combine colour, rare options and location.

### Edit history and what maintainers do

GitHub issues are public. If you post personal data and then edit it out, the edit
history of the issue and its comments stays visible to everyone. Editing does not
erase it. Only deleting the issue (or the comment), or a request to GitHub support,
removes the old versions. If you posted a plate or VIN by mistake, tell a maintainer
at once, and expect the issue to be deleted and re-created without the data. An issue
labelled `privacy-check` does not count towards the limit of one report issue per
account per 12 months, so a clean version can be submitted.

Maintainers review each report before it is added to the YAML file. They can:

- redact the sensitive part before merging into the YAML data,
- reject the report,
- ask the submitter to edit the issue,
- delete the issue if the data cannot be removed otherwise.

Data removal requests: to have a report removed from the repository and the website,
open an issue or contact the maintainers, and mention the issue number. Maintainers
remove the entry from the YAML file and the site. Removal does not affect copies
already redistributed under the licence (see irrevocability above). A request to
erase personal data under the GDPR is handled separately and does not depend on the
licence. The steps, including when the git history is rewritten, are described in
[Removal requests](removal_requests.md).

## Engine type details

Can reliability be classified by engine type using data users share? Yes. The rule
is simple. Type-level data is shared by thousands of identical vehicles, so it does
not identify anyone. Vehicle-level data identifies one car and is not allowed (or
only in coarse form).

The table uses the German Zulassungsbescheinigung Teil I (registration certificate
part I) as the main example. The field codes are harmonised in the EU, so the same
letters appear on the French carte grise (certificat d'immatriculation) and on the
Italian carta di circolazione.

| Data point | Example | Where it is found | Privacy verdict | Reason |
| --- | --- | --- | --- | --- |
| Brand | Renault | D.1 | Safe | Type-level |
| Type / variant / version | JL0H | D.2 | Safe | Type-level, shared by many cars |
| Trade name / model | Trafic | D.3 | Safe | Type-level |
| Engine code | R9M | Engine plate, workshop manual, invoice; not on the document | Safe | Type-level |
| Displacement | 1598 cm3 | P.1 | Safe | Type-level |
| Power | 88 kW | P.2 | Safe | Type-level |
| Fuel | Diesel | P.3 | Safe | Type-level |
| Emission class | Euro 6 | 14 | Safe | Type-level |
| Gearbox type | 6-speed manual, DSG | Not on the document | Safe | Type-level |
| Type-approval number | e2*2007/46*0123 | K | Safe | Identifies the type, not the car |
| HSN / TSN key numbers | 3004 / BEJ | 2.1 / 2.2 | Safe | Identify the model variant, shared by thousands |
| First registration | 2019 or 2019-05-12 | B | Safe; year safest | Required field `date_first_registration`: a year or a date in year-month-day order. A year is enough for rare models |
| Mileage | 120000 or about 120,000 | Odometer | Safe in coarse form | Fine alone; exact km plus exact date can single out a car |
| Colour | Blue | Field R (not present on every document) | Safe in coarse form | Fine alone; not together with rare options and a place |
| Optional equipment | Towbar | Order confirmation | Safe in coarse form | Fine alone; a rare combination can identify |
| VIN / FIN | 17 characters | E | Not allowed | Unique to one car |
| Licence plate | see the check below | A | Not allowed | Identifies the owner |
| Owner name and address | n/a | C.1 | Not allowed | Personal data |

### Conclusion

Classification by engine type is feasible from user-shared data. Engine code,
displacement, power, fuel type and emission norm are all safe. We recommend asking
for them as optional fields in a later schema version. The website can then derive
engine families (for example "1.6 dCi, 88 kW, Euro 6") from these fields and compute
the reliability index per engine, which is often more meaningful than per model.
Contributors can read the type-level values from the fields D.2, P.1, P.2, P.3,
14 and K of their registration certificate, and must not copy the document itself.

## Automated checks

The script `scripts/privacy_check.py` scans text, either an issue body or the data
files, and prints warnings. In CI it runs on data files and on every new or edited
issue.

| Category | What it looks for | Example patterns |
| --- | --- | --- |
| Licence plate, Germany | Town code, letters, digits | `B AB 1234`, `M-KN 1051` |
| Licence plate, France | SIV format | `AB-123-CD` |
| Licence plate, Italy | Two letters, three digits, two letters | `AB 123 CD` |
| Licence plate, Spain | Four digits, three consonants | `1234 BCD` |
| Licence plate, Netherlands | Letter and digit groups with hyphens | `12-ABC-3`, `AB-123-C` |
| Licence plate, United Kingdom | Current format | `AB12 CDE` |
| VIN | 17 characters, no I, O or Q | `VF1RFB00X12345678` |
| E-mail address | `name@domain.tld` | `someone@example.org` |
| Phone number | Digit groups with optional country code | `+49 30 1234567` |

The exact patterns live in the script, which is the authoritative reference.

### What happens on a match

For issues, a workflow posts a comment asking the submitter to edit the issue and
adds the label `privacy-check`. Editing does not remove the old version from the
history (see above). In CI, a match in a data file is reported as a warning for
the maintainers.

### Known false positives

Regular expressions cannot know what a string means. False positives found when
testing the script:

- Model names with a short brand, letters and a digit look like German plates:
  `VW ID 3`, `KIA EV 6`, `BMW X5`.
- Key numbers look like a Spanish plate: `HSN 1727 TSN AKE` matches `1727 TSN`.
- Long numbers starting with 0, such as a repair order `0712345678`, look like a
  phone number.

Engine codes (`R9M`), part numbers such as `03L130277B` and prices such as `EUR 2300`
do not trigger the check.

If the check fires on a harmless string, the submitter can reply on the issue, and a
maintainer will remove the label after reviewing.

### Limits

The check is a warning plus maintainer review, not a guarantee. It does not detect
names, addresses, photos, or plates in countries not listed, and it can miss plates
written with unusual spacing. Contributors remain responsible for what they submit.
