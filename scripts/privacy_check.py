"""Warn about personal data: licence plates, VINs, e-mail addresses, phone numbers.

Usage:
    python scripts/privacy_check.py FILE [FILE ...]
    python scripts/privacy_check.py --env ISSUE_BODY [--hide-values]

Prints one line per finding. Exit code 1 if something is found. Regular expressions
give false positives, so results are warnings for a human to review.
"""

import os
import re
import sys

PATTERNS = {
    "German licence plate (e.g. M-AB 1234)":
        r"\b[A-ZÄÖÜ]{1,3}[- ][A-Z]{1,2}[- ]?[1-9]\d{0,3}[EH]?\b",
    "French or Italian licence plate (e.g. AB-123-CD, AB 123 CD)":
        r"\b[A-Z]{2}[- ]?\d{3}[- ]?[A-Z]{2}\b",
    "Spanish licence plate (e.g. 1234 BCD)":
        r"\b\d{4}[- ]?[BCDFGHJKLMNPRSTVWXYZ]{3}\b",
    "Dutch licence plate (e.g. 12-ABC-3, AB-123-C)":
        r"\b(?:[A-Z]{2}-\d{3}-[A-Z]|\d{2}-[A-Z]{3}-\d|[A-Z]-\d{3}-[A-Z]{2}"
        r"|\d-[A-Z]{3}-\d{2}|[A-Z]{3}-\d{2}-[A-Z]|\d{2}-[A-Z]{2}-[A-Z]{2}"
        r"|[A-Z]{2}-[A-Z]{2}-\d{2}|\d{2}-\d{2}-[A-Z]{2}|[A-Z]{2}-\d{2}-[A-Z]{2})\b",
    "UK licence plate (e.g. AB12 CDE)":
        r"\b[A-Z]{2}\d{2} ?[A-Z]{3}\b",
    "VIN / chassis number (17 characters)":
        r"\b(?=[A-HJ-NPR-Z0-9]*\d)(?=[A-HJ-NPR-Z0-9]*[A-HJ-NPR-Z])[A-HJ-NPR-Z0-9]{17}\b",
    "e-mail address":
        r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b",
    "phone number":
        r"(?:\+|\b00)\d{2}[\d ()/-]{6,}\d|\b0\d{2,4}[ /-]?\d{5,}\b",
}


def find_personal_data(text):
    """Search text for patterns that look like personal data.

    Parameters
    ----------
    text : str
        Text to scan, for example an issue body or a YAML file.

    Returns
    -------
    list of tuple
        (line number, kind, matched text) for each finding.

    Example
    -------
    >>> find_personal_data("My van M-KN 1051 broke")[0][1]
    'German licence plate (e.g. M-AB 1234)'
    """
    findings = []
    for n, line in enumerate(text.splitlines(), start=1):
        for kind, pattern in PATTERNS.items():
            for match in re.finditer(pattern, line):
                findings.append((n, kind, match.group(0)))
    return findings


def main(argv):
    """Scan files or an environment variable and print findings.

    With --hide-values the matched text is not printed, so that the output can be
    posted publicly (for example as an issue comment) without repeating a plate.
    """
    hide = "--hide-values" in argv
    argv = [a for a in argv if a != "--hide-values"]
    if len(argv) == 2 and argv[0] == "--env":
        sources = {f"${argv[1]}": os.environ.get(argv[1], "")}
    else:
        sources = {}
        for name in argv:
            with open(name, encoding="utf-8") as f:
                sources[name] = f.read()
    total = 0
    for name, text in sources.items():
        for n, kind, value in find_personal_data(text):
            shown = "" if hide else f": {value}"
            print(f"{name}:{n}: possible {kind}{shown}")
            total += 1
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
