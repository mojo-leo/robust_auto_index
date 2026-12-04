"""Load and check the gettext translations in locales/.

The .po files are compiled in memory when the site is built, so no compiled .mo
files are stored in the repository.

Usage: python scripts/translations.py    (prints completeness and errors)
"""

import io
import re
import sys

from babel.messages.mofile import write_mo
from babel.messages.pofile import read_po
from babel.support import NullTranslations, Translations

from common import LANGUAGES, ROOT, SOURCE_LANGUAGE

LOCALES = ROOT / "locales"
DOMAIN = "site"
PLACEHOLDER = re.compile(r"\{(\w*)\}")


def po_path(lang):
    """Return the path of the .po file of a language.

    Parameters
    ----------
    lang : str
        Language code, for example "de".

    Returns
    -------
    pathlib.Path
        locales/<lang>/LC_MESSAGES/site.po
    """
    return LOCALES / lang / "LC_MESSAGES" / f"{DOMAIN}.po"


def read_catalog(lang):
    """Read the catalogue of a language.

    Parameters
    ----------
    lang : str
        Language code.

    Returns
    -------
    babel.messages.catalog.Catalog
        Parsed .po file.
    """
    with open(po_path(lang), "rb") as f:
        return read_po(f, locale=lang, domain=DOMAIN)


def load(lang):
    """Return a translations object for a language.

    Parameters
    ----------
    lang : str
        Language code. The source language returns the English text unchanged.

    Returns
    -------
    gettext.NullTranslations
        Object with gettext, ngettext and pgettext methods. Fuzzy entries are not
        used; English is shown for them.
    """
    if lang == SOURCE_LANGUAGE:
        return NullTranslations()
    buffer = io.BytesIO()
    write_mo(buffer, read_catalog(lang), use_fuzzy=False)
    buffer.seek(0)
    return Translations(buffer, domain=DOMAIN)


def _strings(message):
    """Return the msgid and msgstr of a message as lists of strings."""
    ids = message.id if isinstance(message.id, (list, tuple)) else [message.id]
    strs = message.string if isinstance(message.string, (list, tuple)) else [message.string]
    return list(ids), [s for s in strs]


def check(lang):
    """Check a catalogue for placeholder errors and count translated messages.

    Parameters
    ----------
    lang : str
        Language code.

    Returns
    -------
    tuple of (list of str, int, int)
        Error messages, number of translated messages, total number of messages.
    """
    errors = []
    catalog = read_catalog(lang)
    translated = total = 0
    for message in catalog:
        if not message.id:
            continue
        total += 1
        ids, strs = _strings(message)
        if not all(strs) or message.fuzzy:
            continue
        translated += 1
        expected = set(PLACEHOLDER.findall(ids[-1])) | set(PLACEHOLDER.findall(ids[0]))
        for s in strs:
            found = set(PLACEHOLDER.findall(s))
            if found - expected:
                errors.append(f"{lang}: {ids[0]!r}: unknown placeholder(s) "
                              f"{sorted(found - expected)} in {s!r}")
    return errors, translated, total


def main():
    """Print completeness per language; exit 1 on errors."""
    all_errors = []
    for lang in LANGUAGES:
        if lang == SOURCE_LANGUAGE:
            continue
        errors, translated, total = check(lang)
        print(f"{lang}: {translated}/{total} messages translated")
        all_errors += errors
    for err in all_errors:
        print(err)
    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
