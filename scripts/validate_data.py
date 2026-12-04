"""Validate all model YAML files under autos/ against schema version 1.

Usage: python scripts/validate_data.py
Exit code 1 if any error is found.
"""

import datetime
import re
import sys

from common import (AUTOS, FIRST_REGISTRATION_MIN_YEAR, INTEGER_FIELDS, REQUIRED,
                    load_file, model_files, slugify)


def check_first_registration(value):
    """Check the first registration: a year or a year and month, never a full date.

    Parameters
    ----------
    value : int or str or datetime.date
        Value of the first_registration field.

    Returns
    -------
    str or None
        Error message, or None if the value is valid.

    Example
    -------
    >>> check_first_registration("2018-05") is None
    True
    """
    this_year = datetime.date.today().year
    full_date = r"\d{4}-\d{1,2}-\d{1,2}|\d{1,2}[./]\d{1,2}[./]\d{4}"
    if isinstance(value, datetime.date) or (
            isinstance(value, str) and re.fullmatch(full_date, value.strip())):
        return ("'first_registration' must be a year (2018) or year and month "
                "(2018-05), not an exact date: the day can identify a car")
    if isinstance(value, int) and not isinstance(value, bool):
        year = value
    elif isinstance(value, str) and re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", value):
        year = int(value[:4])
    else:
        return f"'first_registration' must be YYYY or YYYY-MM, got {value!r}"
    if not FIRST_REGISTRATION_MIN_YEAR <= year <= this_year:
        return f"'first_registration' year out of range: {year}"
    return None


def check_entry(entry, brand_dir, model_dir):
    """Check one report against the schema.

    Parameters
    ----------
    entry : dict
        One report from a model file.
    brand_dir : str
        Name of the brand directory.
    model_dir : str
        Name of the model directory.

    Returns
    -------
    list of str
        Error messages, empty if the entry is valid.
    """
    if not isinstance(entry, dict):
        return ["entry is not a mapping"]
    errors = [f"missing required field '{k}'" for k in REQUIRED if k not in entry]
    if "first_registration" in entry:
        error = check_first_registration(entry["first_registration"])
        if error:
            errors.append(error)
    language = entry.get("language")
    if language is not None and not (isinstance(language, str)
                                     and re.fullmatch(r"[a-z]{2}", language)):
        errors.append("'language' must be an ISO 639-1 code such as 'de', "
                      f"got {language!r}")
    for key in ["brand", "model", "defect", "description"]:
        if key in entry and not (isinstance(entry[key], str) and entry[key].strip()):
            errors.append(f"'{key}' must be a non-empty string")
    for key in INTEGER_FIELDS:
        value = entry.get(key)
        if value is None:
            continue
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            errors.append(f"'{key}' must be a non-negative integer, got {value!r}")
    km = entry.get("max_km")
    if isinstance(km, int) and not 0 < km < 2_000_000:
        errors.append(f"'max_km' out of range: {km}")
    if isinstance(entry.get("issue"), int) and entry["issue"] < 1:
        errors.append(f"'issue' must be a positive issue number, got {entry['issue']}")
    submitted = entry.get("submitted")
    if submitted is not None and not isinstance(submitted, datetime.date):
        errors.append(f"'submitted' must be a date YYYY-MM-DD, got {submitted!r}")
    if isinstance(entry.get("brand"), str) and slugify(entry["brand"]) != brand_dir:
        errors.append(f"brand '{entry['brand']}' does not match directory '{brand_dir}'")
    if isinstance(entry.get("model"), str) and slugify(entry["model"]) != model_dir:
        errors.append(f"model '{entry['model']}' does not match directory '{model_dir}'")
    return errors


def main():
    """Validate every file and print errors."""
    n_errors = 0
    for path in model_files():
        rel = path.relative_to(AUTOS.parent)
        brand_dir, model_dir = path.parent.parent.name, path.parent.name
        if path.name != f"{brand_dir}_{model_dir}.yaml":
            print(f"{rel}: file name should be {brand_dir}_{model_dir}.yaml")
            n_errors += 1
        try:
            data = load_file(path)
        except Exception as e:  # yaml.YAMLError and decoding errors
            print(f"{rel}: cannot parse YAML: {e}")
            n_errors += 1
            continue
        if not isinstance(data, list):
            print(f"{rel}: top level must be a list of reports")
            n_errors += 1
            continue
        for i, entry in enumerate(data):
            for err in check_entry(entry, brand_dir, model_dir):
                print(f"{rel}: entry {i + 1}: {err}")
                n_errors += 1
    stray = [p for p in AUTOS.rglob("*") if p.is_file() and p not in model_files()]
    for p in stray:
        print(f"{p.relative_to(AUTOS.parent)}: unexpected file location")
        n_errors += 1
    print(f"{len(model_files())} files checked, {n_errors} errors")
    return 1 if n_errors else 0


if __name__ == "__main__":
    sys.exit(main())
