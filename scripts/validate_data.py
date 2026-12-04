"""Validate all model YAML files under autos/ against schema version 1.

Usage: python scripts/validate_data.py
Exit code 1 if any error is found.
"""

import calendar
import datetime
import re
import sys

from common import (AUTOS, DATE_FIELDS, INTEGER_FIELDS, MIN_YEAR, REQUIRED,
                    load_file, model_files, slugify)


def date_range(value):
    """Return the first and last day covered by a date field value.

    Parameters
    ----------
    value : int or str or datetime.date
        A year (2017), a year and month ("2017-05") or a date 2017-05-23.

    Returns
    -------
    tuple of datetime.date or None
        First and last day, or None if the value is not a valid date field value.

    Example
    -------
    >>> date_range("2017-02")
    (datetime.date(2017, 2, 1), datetime.date(2017, 2, 28))
    """
    if isinstance(value, (bool, datetime.datetime)):
        return None
    if isinstance(value, datetime.date):
        return value, value
    if isinstance(value, int) and 1 <= value <= 9999:
        return datetime.date(value, 1, 1), datetime.date(value, 12, 31)
    if isinstance(value, str) and re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", value):
        year, month = int(value[:4]), int(value[5:])
        last = calendar.monthrange(year, month)[1]
        return datetime.date(year, month, 1), datetime.date(year, month, last)
    return None


def check_date(key, value):
    """Check a date field: a year, or a date in year-month-day order.

    Parameters
    ----------
    key : str
        Field name, for example "date_sold".
    value : int or str or datetime.date
        Field value. YAML reads 2017-05-23 as a date.

    Returns
    -------
    str or None
        Error message, or None if the value is valid.

    Example
    -------
    >>> check_date("date_sold", 2026) is None
    True
    >>> check_date("date_sold", "14.03.2026").startswith("'date_sold' must")
    True
    """
    days = date_range(value)
    if days is None:
        return (f"'{key}' must be a year (2017) or a date in year-month-day order "
                f"(2017-05-23), got {value!r}")
    first, _ = days
    today = datetime.date.today()
    if not MIN_YEAR <= first.year <= today.year:
        return f"'{key}' year out of range: {first.year}"
    if first > today:
        return f"'{key}' is in the future: {value}"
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
    valid_dates = {}
    for key in DATE_FIELDS:
        if key not in entry:
            continue
        error = check_date(key, entry[key])
        if error:
            errors.append(error)
        else:
            valid_dates[key] = date_range(entry[key])
    if len(valid_dates) == len(DATE_FIELDS):
        registered, sold = (valid_dates["date_first_registration"],
                            valid_dates["date_sold"])
        # Year-only and year-month values cover a period: report an error only if
        # the whole sale period lies before the whole registration period.
        if sold[1] < registered[0]:
            errors.append(f"'date_sold' ({entry['date_sold']}) is before "
                          f"'date_first_registration' "
                          f"({entry['date_first_registration']})")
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
