# Directory structure

This document describes the layout of the `robust_auto_index` repository and the rules
for the `autos/` directory, which holds the user-submitted reliability data.

## Repository tree

```
robust_auto_index/
  README.md
  LICENSE.md                     # CC BY-SA 4.0 for data, code licence TBD
  requirements.txt               # Python dependencies (PyYAML)
  autos/
    ford/
      tourneo_connect/
        ford_tourneo_connect.yaml
  docs/
    data_specification_yaml_files.md
    directory_structure.md
    privacy_issues.md
    reliability_data_points.md
    website_user_interface.md
  scripts/
    common.py                    # slugify(), file paths, YAML loading
    build_site.py                # renders autos/**/*.yaml to _site/ (index.html, reports.json)
    validate_data.py             # schema checks
    privacy_check.py             # licence plate / VIN / e-mail / phone warnings
    check_issue.py               # checks an issue: 1 to 3 cars, required fields
    issue_to_yaml.py             # converts an issue form body to a YAML entry and appends it
  .github/
    ISSUE_TEMPLATE/car_report.yml
    ISSUE_TEMPLATE/config.yml
    workflows/pages.yml          # validate + build + deploy GitHub Pages
    workflows/issue_privacy_check.yml   # comments a warning on issues with personal data
    workflows/issue_rate_limit.yml      # one report issue per account per 12 months
    workflows/issue_format_check.yml    # comments when an issue cannot be converted
```

The data is released under CC BY-SA 4.0. The licence of the code in `scripts/` has not
been decided yet; until then `LICENSE.md` releases it under CC BY-SA 4.0 too.

## The autos directory

Every car model has its own directory, and every model directory contains one YAML
file:

```
autos/<brand>/<model>/<brand>_<model>.yaml
```

For example: `autos/ford/tourneo_connect/ford_tourneo_connect.yaml`.

`<brand>` and `<model>` are slugs, built with the rules below. The file is a top-level
YAML list. New reports are appended at the end of the list and existing entries are
never reordered. The fields of an entry are defined in
`docs/data_specification_yaml_files.md`.

### Slug rules

A slug is derived from the brand or model name as printed by the manufacturer:

1. Replace `ß` with `ss`, and remove `&` and `+`.
2. Remove accents (`é` becomes `e`, `š` becomes `s`) and convert to lowercase ASCII.
3. Replace every other character that is not a letter or a digit (spaces, hyphens,
   dots, slashes, apostrophes, brackets) with an underscore.
4. Collapse repeated underscores into one and strip leading and trailing underscores.

The reference implementation is `slugify()` in `scripts/common.py`.

| Name | Slug | Path |
| --- | --- | --- |
| Ford Tourneo Connect | `ford`, `tourneo_connect` | `autos/ford/tourneo_connect/ford_tourneo_connect.yaml` |
| Citroën C4 | `citroen`, `c4` | `autos/citroen/c4/citroen_c4.yaml` |
| Škoda Octavia | `skoda`, `octavia` | `autos/skoda/octavia/skoda_octavia.yaml` |
| Alfa Romeo Giulietta | `alfa_romeo`, `giulietta` | `autos/alfa_romeo/giulietta/alfa_romeo_giulietta.yaml` |
| Mercedes-Benz V-Klasse | `mercedes_benz`, `v_klasse` | `autos/mercedes_benz/v_klasse/mercedes_benz_v_klasse.yaml` |
| Renault Trafic | `renault`, `trafic` | `autos/renault/trafic/renault_trafic.yaml` |
| Volkswagen Golf | `volkswagen`, `golf` | `autos/volkswagen/golf/volkswagen_golf.yaml` |
| Peugeot 3008 | `peugeot`, `3008` | `autos/peugeot/3008/peugeot_3008.yaml` |
| Mini Cooper S | `mini`, `cooper_s` | `autos/mini/cooper_s/mini_cooper_s.yaml` |
| Mazda MX-5 | `mazda`, `mx_5` | `autos/mazda/mx_5/mazda_mx_5.yaml` |

The `brand` and `model` fields inside each entry keep the human-readable spelling
(`Mercedes-Benz`, `V-Klasse`). The slug is only used for paths. `validate_data.py`
checks that the path of a file matches the slugs computed from the `brand` and `model`
fields of its entries.

### Why a folder per model

The model folder leaves room for more files later without changing any existing path,
for example a `notes.md` file with maintainer comments, or one file per generation if a
single list becomes too long. Adding a sibling file never moves the data that already
exists.

### Why the file name repeats brand and model

The file name `ford_tourneo_connect.yaml` repeats the folder names. A file that is
downloaded, attached to an e-mail or found with `grep -r` or `find` is then unique and
identifiable without its path. Many files called `data.yaml` would not be.

## Model naming

Car names are not clean identifiers. These rules keep the paths predictable.

### Generations

In v1 there is one file per model name. Trafic II (2001-2014) and Trafic III (2014 to
today) both go into `autos/renault/trafic/renault_trafic.yaml`. The generation is not
part of the path. A `generation` field is planned for a later schema version, so that
the site can filter and group on it. Until then, contributors can mention the
generation in the `description`.

### Badge-engineered twins

Some vehicles are sold under several brands with the same platform and often the same
engines: Renault Trafic, Fiat Talento, Opel Vivaro and Nissan NV300 are an example.
Each name keeps its own brand folder:

```
autos/renault/trafic/renault_trafic.yaml
autos/fiat/talento/fiat_talento.yaml
autos/opel/vivaro/opel_vivaro.yaml
autos/nissan/nv300/nissan_nv300.yaml
```

Files are never duplicated across brands. Reporters name the car they own, and a report
is stored under that name. A cross-brand view by platform or engine code is generated
by the site from data fields (see below).

### Body variants

A body variant sold under its own name is a separate model, as named by the
manufacturer. Ford Tourneo Connect (passenger version) and Ford Transit Connect (van
version) are two models with two files. Trim levels and equipment lines (Titanium,
Trend) are not models and are not part of the path.

### Names per market

The same car can have different names in different markets. Use the name on the
registration certificate, or if that is unclear, the name most common in Europe. Other
names are listed as aliases in a future file `aliases.yaml` maintained by the
maintainers, so that the site can search for any of them. Aliases never create new
directories.

## Classifying by engine

The directory structure stays `brand/model`. A reliability question such as "How do
Renault R9M engines behave?" cuts across brands and models, so a directory tree cannot
answer it. A car has one brand, one model and one engine, but trees only have one
parent. Classification by engine is therefore done with data, not with directories:

- Data fields on each entry: engine code (for example Renault R9M, shared by several
  brands), fuel, displacement and power. These fields are planned for a later schema
  version and are optional.
- A generated index (not implemented yet): `scripts/build_site.py` will read all files
  and build pages grouped by engine code, next to the pages per brand and model.

An optional file `engines/<engine_code>.yaml` may be added later to describe each
engine family: manufacturer, displacement, fuel, and the models in which it is used.
This is reference data written by the maintainers. It is not a user submission and is
not created from issue forms. The site can combine it with the reports to show the
engine description above the list of defects.
