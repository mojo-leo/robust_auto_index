"""Shared helpers for the robust_auto_index scripts."""

import datetime
import pathlib
import re
import unicodedata

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUTOS = ROOT / "autos"
REQUIRED = ["brand", "model", "max_km", "date_first_registration", "date_sold",
            "description"]
OPTIONAL = ["defect", "resale_price_eur", "repair_price_eur", "submitted", "issue",
            "language"]
SOURCE_LANGUAGE = "en"
LANGUAGES = ["en", "de", "fr", "it"]
LANGUAGE_NAMES = {"en": "English", "de": "Deutsch", "fr": "Français", "it": "Italiano"}
# Babel locale used for number and date formatting.
FORMAT_LOCALES = {"en": "en_GB", "de": "de_DE", "fr": "fr_FR", "it": "it_IT"}
MIN_YEAR = 1900
# Each date field holds a year (2017), a year and month ("2017-05") or a date
# (2017-05-23).
DATE_FIELDS = ["date_first_registration", "date_sold"]
INTEGER_FIELDS = ["max_km", "resale_price_eur", "repair_price_eur", "issue"]


def slugify(name):
    """Turn a brand or model name into a directory slug.

    Parameters
    ----------
    name : str
        Display name, for example "Mercedes-Benz" or "Citroën".

    Returns
    -------
    str
        Lowercase ASCII slug with underscores.

    Example
    -------
    >>> slugify("Mercedes-Benz V-Klasse")
    'mercedes_benz_v_klasse'
    """
    name = name.replace("ß", "ss").replace("&", "").replace("+", "")
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))
    name = name.encode("ascii", "ignore").decode().lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")


def model_path(brand, model):
    """Return the YAML file path for a brand and model.

    Parameters
    ----------
    brand : str
        Brand display name.
    model : str
        Model display name.

    Returns
    -------
    pathlib.Path
        Path such as autos/ford/tourneo_connect/ford_tourneo_connect.yaml.
    """
    b, m = slugify(brand), slugify(model)
    return AUTOS / b / m / f"{b}_{m}.yaml"


def model_files():
    """List all model YAML files under autos/.

    Returns
    -------
    list of pathlib.Path
        Sorted list of files.
    """
    return sorted(AUTOS.glob("*/*/*.yaml"))


def load_file(path):
    """Load one model file.

    Parameters
    ----------
    path : pathlib.Path
        Path to a model YAML file.

    Returns
    -------
    list
        The parsed top-level list (empty list for an empty file).
    """
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return [] if data is None else data


def to_jsonable(entry):
    """Convert dates in a report to ISO strings.

    Parameters
    ----------
    entry : dict
        One report.

    Returns
    -------
    dict
        Copy with datetime.date values as strings.
    """
    return {
        k: v.isoformat() if isinstance(v, datetime.date) else v
        for k, v in entry.items()
    }
