# Data specification: YAML files (schema version 1)

## Purpose

This document specifies the YAML files that hold the reports of the Robust Auto Index.
Each report describes one car: how far it went with its owner, and, if there was one,
the defect that made the owner sell or scrap it. The files are the single source of
truth: the GitHub Pages site, the validation scripts and any reliability index are all
computed from them.

The key words MUST, SHOULD and MAY are used as in RFC 2119.

## File location and naming

There is one file per model:

```
autos/<brand>/<model>/<brand>_<model>.yaml
```

Example: `autos/ford/tourneo_connect/ford_tourneo_connect.yaml`.

Brand and model slugs are lowercase ASCII. Spaces and hyphens become underscores and
accents are removed (Citroën becomes `citroen`, Mercedes-Benz becomes `mercedes_benz`).
See [directory_structure.md](directory_structure.md) for details.

## File format

- The file MUST be valid YAML 1.2, restricted to the subset of plain mappings,
  sequences and scalars. Anchors, aliases, tags and multiple documents are not allowed.
- The encoding MUST be UTF-8, without byte order mark.
- Indentation MUST use 2 spaces. Tabs are not allowed.
- The top-level node MUST be a sequence (list). Each item is one report.
- Each item MUST be self-contained. It repeats `brand` and `model` and does not refer to
  other items.

### Append-only

A new report is appended at the end of the file as a new list item. Existing lines are
never edited to add a report. This has three benefits:

- Merging is trivial: two pull requests that add reports only conflict at the end of
  the file, and the conflict is resolved by keeping both items.
- The git history of a file is the history of the reports, which keeps attribution
  clear.
- Maintainers do not need to restructure anything when a model gets its first, tenth or
  hundredth report.

Corrections to an existing report (typos, removal of personal data) are allowed and are
made in a separate commit.

## Fields

| Field | Type | Required | Constraints | Example |
| --- | --- | --- | --- | --- |
| `brand` | string | yes | Display name. After slugging, it MUST equal the brand directory. | `Ford` |
| `model` | string | yes | Display name. After slugging, it MUST equal the model directory. | `Tourneo Connect` |
| `max_km` | integer | yes | Odometer reading when the owner stopped using or sold the car. 0 < value < 2,000,000. | `230000` |
| `date_first_registration` | integer or date | yes | Year (`YYYY`) or date in year-month-day order (`YYYY-MM-DD`) of first registration. See [Date fields](#date-fields). | `2017` or `2017-05-23` |
| `date_sold` | integer or date | yes | Year (`YYYY`) or date in year-month-day order (`YYYY-MM-DD`) on which the owner sold or scrapped the car. See [Date fields](#date-fields). | `2026` or `2026-03-14` |
| `description` | string | yes | Free-form text, may span several lines. Not empty. No personal data. | see example |
| `defect` | string | no | Short name of the defect that made the owner sell or scrap the car. Omit it when the car had no such defect. Not empty when present. | `Leaking injectors` |
| `resale_price_eur` | integer | no | Price obtained when selling, in EUR. Value >= 0. | `2300` |
| `repair_price_eur` | integer | no | Quoted or estimated repair cost, in EUR. Value >= 0. | `3000` |
| `submitted` | date | no | ISO 8601 date (`YYYY-MM-DD`) on which the report was added. | `2026-12-04` |
| `language` | string | no | ISO 639-1 code (two lowercase letters) of the language of `description` and `defect`. Set by the maintainer with `issue_to_yaml.py --language`. | `de` |
| `issue` | integer | no | Number of the GitHub issue of the submission. Gives provenance and attribution. Value > 0. | `1` |

Notes:

- Numbers are written without thousands separators, units or quotes.
- A report without `defect` is valid: it says that the car reached `max_km` without a
  defect that ended ownership. This matters for a reliability index (see
  [reliability_data_points.md](reliability_data_points.md)).
- Prices are in EUR. For another currency, convert to EUR and state the original amount
  and the exchange rate in `description`.
- Omit an optional field when the value is unknown. Do not write `null`, `0` or `n/a`.
- For a `description` longer than one line, use the folded block style (`>-`) or the
  literal block style (`|-`, keeps line breaks; used by `issue_to_yaml.py`).

### Date fields

Fields whose name starts with `date_` (`date_first_registration`, `date_sold`) accept
the same values:

| Written as | Meaning | Example |
| --- | --- | --- |
| `YYYY` | Year only, recommended when the exact date is not needed | `2017` |
| `YYYY-MM-DD` | Exact date | `2017-05-23` |
| `YYYY-MM` | Year and month | `2017-05` |

- Dates are written in year-month-day order (ISO 8601), unquoted: `2017-05-23`. This
  avoids the confusion between European (`23.05.2017`) and American (`05/23/2017`)
  formats, which are refused. In the issue form, `20170523` is also accepted and
  converted to `2017-05-23`.
- The year is between 1900 and the current year, and a date is not in the future.
- `date_sold` is not before `date_first_registration`. A year covers the whole year,
  so `date_first_registration: 2017-05-23` with `date_sold: 2017` is valid.
- A year is enough for most analyses, and it is safer: exact dates help to
  re-identify a car (see [privacy_issues.md](privacy_issues.md)).

## Example file

The first entry is the reference report from the maintainer. The second entry is
**fictitious** and only illustrates a file with several reports. It is not real data and
MUST NOT be committed to `autos/`.

```yaml
- brand: Ford
  model: Tourneo Connect
  max_km: 230000
  date_first_registration: 2017
  date_sold: 2026
  defect: Leaking injectors
  description: >-
    Sold the car because the injectors were leaking. The repair was quoted at
    3,000 EUR, which was more than the car was worth, so it was sold as is.
  resale_price_eur: 2300
  repair_price_eur: 3000
  submitted: 2026-12-04
  issue: 1

# Fictitious entry, for illustration only
- brand: Ford
  model: Tourneo Connect
  max_km: 145000
  date_first_registration: 2016-03-14
  date_sold: 2025
  defect: Worn dual-mass flywheel
  description: >-
    Clutch judder and noise at idle. The garage said the flywheel had to be replaced.
    The owner scrapped the car instead of repairing it.
  repair_price_eur: 1800
  submitted: 2026-12-10
  issue: 2
```

## Mapping from the issue form

The form `.github/ISSUE_TEMPLATE/car_report.yml` has one text box, "Cars", pre-filled
with an empty YAML entry with the fields of this specification. An example is shown in
the description above the text box.
The submitter fills in the values and may copy the block to report up to 3 cars in one
issue. Two checkboxes (CC BY-SA 4.0, no personal data) must be ticked.

Rules for an issue:

- 1 to 3 cars per issue, one issue per GitHub account per 12 months (maintainers are
  exempt). To add a car later, the submitter edits the issue.
- Each car has the fields of this specification, except `submitted` and `issue`, which
  are added during conversion. Unknown fields are refused.
- Numbers written by people are accepted: `140.000 km` or `12 000 €` are read as
  140000 and 12000.

`scripts/check_issue.py` checks these rules when an issue is opened or edited. The
workflow `issue_format_check.yml` comments and adds the label `needs-fix` when the
issue cannot be converted. `scripts/issue_to_yaml.py` then converts the cars and
appends each one to its model file, creating the directory and file if the model is
new. Running it again after an edit appends only the new cars: a car with the same
`issue`, `brand`, `model`, `max_km`, `date_first_registration`, `date_sold` and `defect`
is skipped.
The maintainer reviews the result and the warnings of `privacy_check.py` before
committing.

## Validation rules

`scripts/validate_data.py` runs in CI on every data file and fails the build when:

- the file is not valid YAML, is not UTF-8 or its top-level node is not a list;
- an item is not a mapping, or a required field is missing or empty;
- a field has the wrong type (for example `max_km: "230 000"` or a float);
- `max_km` is not in the range 0 < value < 2,000,000;
- a price is negative or not an integer;
- a date field is not a year or a date in year-month-day order, its year is before
  1900 or in the future, or the date is in the future;
- `date_sold` is before `date_first_registration`;
- `language` is not two lowercase letters;
- `submitted` is not a valid ISO date;
- `brand` or `model` does not match the directory after slugging;
- the file name is not `<brand>_<model>.yaml` for its directory.

Unknown keys do not fail validation in version 1. The site ignores them.

`scripts/privacy_check.py` runs on data files and on new issues. It warns about
patterns that look like licence plates, VINs, e-mail addresses and phone numbers. A
warning does not fail the build, but a maintainer MUST resolve it before merging. See
[privacy_issues.md](privacy_issues.md).

## Versioning

This document describes schema version 1. Files do not carry a version number. Version
1 is defined by the fields above.

A later version may add optional fields, for example `engine_code`, `fuel`,
`gearbox` or `country`. Candidates are explored in
[reliability_data_points.md](reliability_data_points.md). The rules for such changes
are:

- New fields MUST be optional. A v1 file stays valid without any change.
- The meaning, type and constraints of existing fields MUST NOT change.
- Tools MUST ignore keys they do not know, so that old tools read new files.
- A change that removes or redefines a field, or makes a new field required, is a
  breaking change. It requires a new major schema version, a migration script and an
  update of this document.

Until a new version is released, contributors can already add extra keys, but the site
will not display them.

## Licence

All reports are released under the
[Creative Commons Attribution-ShareAlike 4.0 International licence (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/).
Submitters accept it by ticking the checkbox in the issue form. The `issue` field links
each report to that acceptance.

Reports MUST NOT contain personal data: no licence plate, no VIN, no names, no
addresses, no phone numbers or e-mail addresses. See
[privacy_issues.md](privacy_issues.md).
