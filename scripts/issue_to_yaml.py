"""Convert a car report issue (up to 3 cars) to YAML entries and append them.

Usage:
    gh issue view 12 --json body --jq .body > /tmp/body.md
    python scripts/issue_to_yaml.py /tmp/body.md --issue 12 [--language de] [--dry-run]

Each car is appended at the end of autos/<brand>/<model>/<brand>_<model>.yaml. Running
the script again after the submitter edited the issue only appends the new cars: a car
already present with the same issue, brand, model, max_km, date_first_registration and
defect is skipped.
Review the result (and run privacy_check.py and validate_data.py) before committing.
"""

import argparse
import datetime
import sys

import yaml

from check_issue import parse_cars
from common import load_file, model_path
from privacy_check import find_personal_data

KEY = ["issue", "brand", "model", "max_km", "date_first_registration", "date_sold",
       "defect"]


class _BlockDumper(yaml.SafeDumper):
    """YAML dumper that writes multi-line strings as literal blocks."""


def _str_presenter(dumper, data):
    style = "|" if "\n" in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)


_BlockDumper.add_representer(str, _str_presenter)


def already_present(entry, path):
    """Tell whether an entry from the same issue is already in the file.

    Parameters
    ----------
    entry : dict
        New entry, with its issue number.
    path : pathlib.Path
        Model file.

    Returns
    -------
    bool
        True if an entry with the same issue, brand, model, max_km,
        date_first_registration and defect exists.
    """
    if not path.exists():
        return False
    key = [entry.get(k) for k in KEY]
    return any([old.get(k) for k in KEY] == key for old in load_file(path))


def main():
    """Parse arguments, convert the issue and append the cars."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("body_file")
    parser.add_argument("--issue", type=int, required=True)
    parser.add_argument("--language", help="ISO 639-1 code of the descriptions, e.g. de")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    with open(args.body_file, encoding="utf-8") as f:
        body = f.read()
    cars, problems = parse_cars(body)
    if problems:
        print("Cannot convert the issue:", *problems, sep="\n- ", file=sys.stderr)
        return 1
    today = datetime.date.today()
    for car in cars:
        entry = {**car, "submitted": today, "issue": args.issue}
        if args.language:
            entry["language"] = args.language
        path = model_path(entry["brand"], entry["model"])
        if already_present(entry, path):
            print(f"# {path}: car already present, skipped")
            continue
        text = yaml.dump([entry], Dumper=_BlockDumper, allow_unicode=True,
                         sort_keys=False, width=88)
        for n, kind, value in find_personal_data(text):
            print(f"WARNING line {n}: possible {kind}: {value}", file=sys.stderr)
        print(f"# {path}\n{text}")
        if args.dry_run:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        existing = path.read_text(encoding="utf-8") if path.exists() else ""
        if existing and not existing.endswith("\n"):
            existing += "\n"
        path.write_text(existing + text, encoding="utf-8")
        print(f"Appended to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
