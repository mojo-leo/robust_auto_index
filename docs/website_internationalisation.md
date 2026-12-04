# Website internationalisation (specification)

This document specifies how the website, the issue forms and the automated messages
are translated. Version 1 supports four languages: English (`en`, source language),
German (`de`), French (`fr`) and Italian (`it`). It extends
[website_user_interface.md](website_user_interface.md).

## Scope

Translated in version 1:

- All text of the generated website: titles, introduction, table headers, flags,
  buttons, footer, and a user-facing page with the privacy and licence rules.
- The issue form: one form per language.
- The comments posted by the workflows (privacy check, format check, submission limit).
- The controlled vocabulary of components, once it is introduced (see
  [reliability_data_points.md](reliability_data_points.md)).

Not translated:

- User reports. A description stays in the language it was written in. Machine
  translation is out of scope.
- Data field names (`brand`, `max_km`, `first_registration`...) and slugs. They are
  identifiers, identical in all languages, including in the YAML block of the forms.
- Brand and model names.
- The documents in `docs/`, which are written for maintainers, in English.

## Translation files

Translations are stored with GNU gettext, the standard format for software
translations:

```
babel.cfg                          # what pybabel extracts from the scripts
locales/
  site.pot                         # template: all source strings, generated
  de/LC_MESSAGES/site.po           # German translations
  fr/LC_MESSAGES/site.po           # French translations
  it/LC_MESSAGES/site.po           # Italian translations
```

- English is the source language: the `msgid` is the English text. There is no
  `en/site.po`; English is shown when a string has no translation.
- Files are UTF-8. Each `.po` file has the standard header with `Language`,
  `Plural-Forms` and `Content-Type: text/plain; charset=UTF-8`.
- `msgctxt` separates identical English words with different meanings, for example
  `msgctxt "issue form label"` and `msgctxt "component"`.
- Placeholders use Python named format: `{count} reports`, flagged
  `#, python-brace-format`. A translation must keep the same placeholders.
- Plurals use `msgid_plural` and `msgstr[n]`.
- Translator comments (`#.`) explain where a string appears and give its maximum
  length when space is short (table headers, badges).
- The compiled `.mo` files are built in CI and not committed (`.gitignore`).

Example from `locales/de/LC_MESSAGES/site.po`:

```po
#. Column header in the reports table. Short.
msgctxt "table header"
msgid "First reg."
msgstr "Erstzul."

#, python-brace-format
msgid "{count} report"
msgid_plural "{count} reports"
msgstr[0] "{count} Bericht"
msgstr[1] "{count} Berichte"
```

## Tools and workflow

- Python package [Babel](https://babel.pocoo.org/) extracts strings, updates the `.po`
  files, compiles them, and formats numbers and dates per locale.
- In `scripts/build_site.py`, every user-facing string is wrapped in `_()` (or
  `ngettext()` for plurals) from Python's `gettext` module. The build loads one
  catalogue per language and renders the site once per language.

```sh
pybabel extract -F babel.cfg -c "#." -o locales/site.pot scripts/
pybabel update -i locales/site.pot -d locales -D site     # after changing strings
pybabel compile -d locales -D site                        # in CI, before the build
```

Translators edit a `.po` file with any text editor, Poedit or a web platform such as
Weblate (free hosting for libre projects), and open a pull request. A new language is
added with `pybabel init -l <code>` and an entry in the list of languages in
`scripts/common.py`.

## Checks in CI

- `msgfmt --check` (or `pybabel compile --statistics`) on each `.po` file: syntax,
  placeholders, plural forms. An error fails the build.
- Completeness: the build prints the share of translated strings per language. A
  missing translation does not fail the build; the English text is shown instead.
- `fuzzy` entries (marked for review after the English text changed) are not used;
  English is shown until a translator confirms them.
- Generated issue forms (see below) must be up to date with the `.po` files.

## Website structure

One directory per language, with the same structure and slugs:

| URL | Content |
| --- | --- |
| `/` | English page with a language switcher |
| `/en/`, `/de/`, `/fr/`, `/it/` | Home page per language |
| `/<lang>/autos/<brand>/<model>/` | Model pages (when introduced) |
| `/<lang>/rules/` | Privacy and licence rules for submitters |
| `/reports.json` | Data, language-independent |

- Every page has `<html lang="...">` and `<link rel="alternate" hreflang="...">` to
  the same page in the other languages, plus `hreflang="x-default"` to English.
- A language switcher in the header links to the same page in each language, with
  the language names written in that language: English, Deutsch, Français, Italiano.
- GitHub Pages cannot choose the language from the browser settings on the server.
  The root page shows English. A small optional script may suggest the visitor's
  language (from `navigator.language`) with a link; it never redirects
  automatically and stores nothing.

## Locale formatting

Numbers, prices and dates are formatted with Babel for each locale. Stored data is
unchanged. The values below are Babel's output (checked with Babel 2.x):

| Value | Babel call | en | de | fr | it |
| --- | --- | --- | --- | --- | --- |
| Mileage | `format_decimal` + " km" | 230,000 km | 230.000 km | 230 000 km | 230.000 km |
| Price | `format_currency`, locale pattern without decimals | €2,300 | 2.300 € | 2 300 € | 2.300 € |
| First registration `2012-05` | `format_date(..., "MMMM y")` | May 2012 | Mai 2012 | mai 2012 | maggio 2012 |
| Submission date | `format_date(..., "medium")` | 4 Dec 2026 | 04.12.2026 | 4 déc. 2026 | 4 dic 2026 |

- Prices are whole euros. Babel's default pattern adds decimals (`2.300,00 €`), so the
  build removes `.00` from the locale's currency pattern.
- English uses the `en_GB` locale for dates (`4 Dec 2026`), which is closer to the
  European audience than US English (`Dec 4, 2026`).
- A first registration stored as a year only (`2012`) is shown as the year.

## Terminology

Key terms are translated consistently. The `.po` files follow this glossary, and
translators extend it.

| English | Deutsch | Français | Italiano |
| --- | --- | --- | --- |
| first registration | Erstzulassung | première mise en circulation | prima immatricolazione |
| mileage | Kilometerstand | kilométrage | chilometraggio |
| defect | Mangel, Defekt | défaut, panne | difetto, guasto |
| repair price | Reparaturkosten | coût de réparation | costo di riparazione |
| resale price | Verkaufspreis | prix de revente | prezzo di rivendita |
| licence plate | Kennzeichen | plaque d'immatriculation | targa |
| VIN | Fahrzeug-Identifizierungsnummer (FIN) | numéro d'identification du véhicule (VIN) | numero di telaio (VIN) |
| registration certificate | Zulassungsbescheinigung | certificat d'immatriculation (carte grise) | carta di circolazione |
| report | Bericht | signalement | segnalazione |

## Issue forms

GitHub issue forms have no translation mechanism, so there is one form per language:

```
.github/ISSUE_TEMPLATE/car_report_en.yml
.github/ISSUE_TEMPLATE/car_report_de.yml
.github/ISSUE_TEMPLATE/car_report_fr.yml
.github/ISSUE_TEMPLATE/car_report_it.yml
```

- The forms are generated by `scripts/build_issue_forms.py` from one template and the
  `.po` files, so that the four forms never drift apart. The generated files are
  committed, because GitHub reads them from the repository.
- Each form adds two labels: `car-report` and `lang-<code>`. The submission limit counts
  `car-report` issues across all languages.
- The YAML block keeps the English field names. Only the comments and the example
  text in it are translated. The example uses the local date format in a comment,
  for example `# first_registration: 2012-05   (Mai 2012)`.
- Section labels ("Cars", "Licence and privacy") are translated.
  `scripts/check_issue.py` maps the labels of all languages back to the same
  sections, using the `.po` files.
- The "Submit a report" button on each language version of the site links to the form
  of that language (`?template=car_report_de.yml`).
- Links to the licence point to the official Creative Commons deed in that language,
  for example `https://creativecommons.org/licenses/by-sa/4.0/deed.de`.

## Workflow comments

The privacy check, format check and submission limit workflows read the `lang-<code>`
label of the issue and post their comment in that language, falling back to English.
The messages are in the same catalogue, with `msgctxt "workflow comment"`. Error
messages of `check_issue.py` (for example "missing required field") are translated the
same way; field names inside them stay in English because users type them in the YAML
block.

## Data

An optional field records the language of a report:

```yaml
  language: de   # optional, ISO 639-1 code, set by issue_to_yaml.py from lang-<code>
```

The website shows the language next to each description, so that a reader knows what
to expect, and can later filter reports by language. This field is added to
[data_specification_yaml_files.md](data_specification_yaml_files.md) when the
translated forms go live.

## Out of scope for version 1

- Other languages (Spanish, Dutch, Polish... can be added with `pybabel init`).
- Translation of user descriptions.
- Right-to-left scripts.
- Translated maintainer documentation.
