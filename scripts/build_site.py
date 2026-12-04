"""Build the static GitHub Pages site from autos/**/*.yaml, in several languages.

Usage: python scripts/build_site.py [OUTPUT_DIR]   (default: _site)

Writes:
    index.html                 English home page with a language switcher
    <lang>/index.html          home page per language
    <lang>/rules/index.html    privacy and licence rules per language
    reports.json               all reports (CC BY-SA 4.0)

Translations come from locales/<lang>/LC_MESSAGES/site.po (see
docs/website_internationalisation.md). User-facing strings are wrapped in _(),
ngettext() or pgettext() so that pybabel can extract them.
"""

import datetime
import html
import json
import os
import pathlib
import statistics
import sys

from babel import Locale
from babel.dates import format_date
from babel.numbers import format_currency, format_decimal

import translations
from common import (FORMAT_LOCALES, LANGUAGE_NAMES, LANGUAGES, ROOT,
                    SOURCE_LANGUAGE, load_file, model_files, to_jsonable)

REPO = os.environ.get("GITHUB_REPOSITORY", "mojo-leo/robust_auto_index")
REPO_URL = f"https://github.com/{REPO}"
FORM_URL = f"{REPO_URL}/issues/new?template=car_report.yml"
SITE_NAME = "Robust Auto Index"
FIELDS = ["brand", "model", "max_km", "date_first_registration", "date_sold",
          "description", "defect", "resale_price_eur", "repair_price_eur"]

CSS = """
:root { --bg:#fbfaf8; --fg:#1f2328; --muted:#5f6670; --line:#dcd9d3; --accent:#1d5fa8; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#16181b; --fg:#e6e6e3; --muted:#a0a4aa; --line:#33373c; --accent:#7fb2ec; }
}
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--fg);
  font:16px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; }
main { max-width:1100px; margin:0 auto; padding:16px 16px 64px; }
nav.lang { display:flex; gap:12px; justify-content:flex-end; font-size:0.9rem; }
nav.lang a[aria-current] { color:var(--fg); font-weight:600; text-decoration:none; }
h1 { font-size:1.8rem; margin:16px 0 0; } h2 { margin-top:40px; font-size:1.25rem; }
p.subtitle { margin:0 0 12px; color:var(--muted); font-size:1.1rem; }
p.lead, p.note { color:var(--muted); max-width:70ch; }
p.note { font-size:0.9rem; }
a { color:var(--accent); }
a.button { display:inline-block; padding:8px 14px; border:1px solid var(--accent);
  border-radius:6px; text-decoration:none; font-weight:600; }
.table-wrap { overflow-x:auto; }
table { border-collapse:collapse; width:100%; font-size:0.95rem; }
th, td { text-align:left; padding:6px 8px; border-bottom:1px solid var(--line);
  vertical-align:top; }
th { color:var(--muted); font-weight:600; }
td.num, th.num { text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap; }
td.desc { white-space:pre-line; min-width:24ch; }
span.lang { color:var(--muted); font-size:0.8rem; }
code { font-size:0.95em; }
footer { margin-top:48px; color:var(--muted); font-size:0.9rem; }
"""


class Page:
    """Translation and formatting helpers for one language.

    Parameters
    ----------
    lang : str
        Language code, for example "de".
    """

    def __init__(self, lang):
        self.lang = lang
        self.tr = translations.load(lang)
        self.locale = FORMAT_LOCALES[lang]
        pattern = Locale.parse(self.locale).currency_formats["standard"].pattern
        self.currency_pattern = pattern.replace(".00", "")

    def km(self, value):
        """Format a distance, e.g. 230.000 km."""
        return format_decimal(value, locale=self.locale) + " km"

    def eur(self, value):
        """Format a price in whole euros, or a dash."""
        if value is None:
            return "–"
        return format_currency(value, "EUR", format=self.currency_pattern,
                               locale=self.locale, currency_digits=False)

    def date(self, value):
        """Format a date field (2012, "2012-05" or "2012-05-23")."""
        if isinstance(value, str) and len(value) == 10:
            day = datetime.date.fromisoformat(value)
            return format_date(day, "medium", locale=self.locale)
        if isinstance(value, str) and len(value) == 7:
            month = datetime.date(int(value[:4]), int(value[5:]), 1)
            return format_date(month, "MMM y", locale=self.locale)
        return str(value)


def collect():
    """Load all reports with their source file.

    Returns
    -------
    list of dict
        Reports with an extra "file" key (path relative to the repository).
    """
    reports = []
    for path in model_files():
        for entry in load_file(path):
            item = to_jsonable(entry)
            item["file"] = str(path.relative_to(ROOT))
            reports.append(item)
    return reports


def layout(page, base, path, title, body):
    """Wrap a page body in the HTML document with language links.

    Parameters
    ----------
    page : Page
        Language of the page.
    base : str
        Relative path from this page to the site root, e.g. "../".
    path : str
        Path of the page inside a language directory, "" or "rules/".
    title : str
        Document title.
    body : str
        HTML of the main content.

    Returns
    -------
    str
        Complete HTML document.
    """
    _ = page.tr.gettext
    e = html.escape
    alternates = "".join(
        f'<link rel="alternate" hreflang="{lang}" href="{base}{lang}/{path}">'
        for lang in LANGUAGES)
    alternates += f'<link rel="alternate" hreflang="x-default" href="{base}{path}">'
    links = []
    for lang in LANGUAGES:
        current = ' aria-current="true"' if lang == page.lang else ""
        links.append(f'<a href="{base}{lang}/{path}" lang="{lang}"{current}>'
                     f"{LANGUAGE_NAMES[lang]}</a>")
    return f"""<!doctype html>
<html lang="{page.lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>{alternates}<style>{CSS}</style></head>
<body><main>
<nav class="lang" aria-label="{e(_("Language"))}">{''.join(links)}</nav>
{body}
</main></body></html>
"""


def render_home(page, reports, base):
    """Render the home page of one language.

    Parameters
    ----------
    page : Page
        Language of the page.
    reports : list of dict
        Output of collect().
    base : str
        Relative path to the site root.

    Returns
    -------
    str
        Complete HTML document.
    """
    _, ngettext, pgettext = page.tr.gettext, page.tr.ngettext, page.tr.pgettext
    e = html.escape
    models = {}
    for r in reports:
        models.setdefault((r["brand"], r["model"]), []).append(r)
    model_rows = []
    for (brand, model), items in sorted(models.items()):
        kms = [r["max_km"] for r in items]
        median = page.km(int(statistics.median(kms))) if len(kms) >= 3 else "–"
        model_rows.append(
            f"<tr><td>{e(brand)}</td><td>{e(model)}</td>"
            f"<td class=num>{len(items)}</td><td class=num>{median}</td>"
            f"<td><a href='{REPO_URL}/blob/main/{e(items[0]['file'])}'>"
            f"{e(pgettext('link to data file', 'data'))}</a></td></tr>")
    report_rows = []
    for r in sorted(reports, key=lambda r: (r["brand"], r["model"], r["max_km"])):
        issue = (f"<a href='{REPO_URL}/issues/{int(r['issue'])}'>#{int(r['issue'])}</a>"
                 if r.get("issue") else "")
        language = (f" <span class=lang>[{e(r['language'])}]</span>"
                    if r.get("language") else "")
        report_rows.append(
            f"<tr><td>{e(r['brand'])} {e(r['model'])}</td>"
            f"<td class=num>{e(page.date(r['date_first_registration']))}</td>"
            f"<td class=num>{e(page.date(r['date_sold']))}</td>"
            f"<td class=num>{page.km(r['max_km'])}</td>"
            f"<td>{e(r.get('defect', '–'))}</td>"
            f"<td class=num>{page.eur(r.get('repair_price_eur'))}</td>"
            f"<td class=num>{page.eur(r.get('resale_price_eur'))}</td>"
            f"<td class=desc>{e(r['description'])}{language}</td>"
            f"<td>{issue}</td></tr>")
    counts = " · ".join([
        ngettext("{count} report", "{count} reports", len(reports)).format(
            count=len(reports)),
        ngettext("{count} model", "{count} models", len(models)).format(
            count=len(models)),
    ])
    licence = (f'<a href="https://creativecommons.org/licenses/by-sa/4.0/'
               f'deed.{page.lang}">CC BY-SA 4.0</a>')
    footer = e(_("Data released under {licence} by the robust_auto_index contributors. "
                 "Source code and data: {repo}.")).format(
        licence=licence, repo=f'<a href="{REPO_URL}">{e(REPO)}</a>')
    body = f"""<h1>{SITE_NAME}</h1>
<p class="subtitle">{e(_("Car reliability, reported by owners"))}</p>
<p class="lead">{e(_("Car owners report how far their car went and the defect that "
                     "made them sell or scrap it."))}
{e(counts)}. {e(_("Small numbers: read individual reports, not averages."))}</p>
<p><a class="button" href="{FORM_URL}">{e(_("Submit a report"))}</a>
&nbsp; <a href="{base}{page.lang}/rules/">{e(_("Rules: privacy and licence"))}</a>
&nbsp; <a href="{base}reports.json">{e(_("Download data (JSON)"))}</a></p>
<p class="note">{e(_("Requires a GitHub account. One issue per account per 12 months, "
                     "with up to 3 cars. The form is in English: you can write the "
                     "description in your own language."))}</p>
<h2>{e(_("Models"))}</h2>
<div class="table-wrap"><table><thead><tr>
<th>{e(pgettext("table header", "Brand"))}</th><th>{e(pgettext("table header", "Model"))}</th><th class=num>{e(pgettext("table header", "Reports"))}</th>
<th class=num>{e(pgettext("table header", "Median km"))}</th><th>{e(pgettext("table header", "Source"))}</th></tr></thead>
<tbody>{''.join(model_rows)}</tbody></table></div>
<h2>{e(_("All reports"))}</h2>
<div class="table-wrap"><table><thead><tr>
<th>{e(pgettext("table header", "Car"))}</th><th class=num>{e(pgettext("table header", "First reg."))}</th><th class=num>{e(pgettext("table header", "Sold"))}</th><th class=num>{e(pgettext("table header", "Km"))}</th>
<th>{e(pgettext("table header", "Defect"))}</th><th class=num>{e(pgettext("table header", "Repair"))}</th><th class=num>{e(pgettext("table header", "Resale"))}</th>
<th>{e(pgettext("table header", "Description"))}</th><th>{e(pgettext("table header", "Issue"))}</th></tr></thead>
<tbody>{''.join(report_rows)}</tbody></table></div>
<footer>{footer}</footer>"""
    return layout(page, base, "", SITE_NAME, body)


def render_rules(page, base):
    """Render the privacy and licence rules page of one language.

    Parameters
    ----------
    page : Page
        Language of the page.
    base : str
        Relative path to the site root.

    Returns
    -------
    str
        Complete HTML document.
    """
    _, pgettext = page.tr.gettext, page.tr.pgettext
    e = html.escape
    fields = {
        # TRANSLATORS: Explanation of a field of the English issue form.
        "brand": _("Manufacturer, as on the registration certificate. Required."),
        "model": _("Model name, without engine or trim. Required."),
        "max_km": _("Kilometres reached when you sold or stopped using the car. "
                    "Required."),
        "date_first_registration": _(
            "Year of first registration (2017) or full date in "
            "year-month-day order (2017-05-23). Required."),
        "date_sold": _(
            "Year in which you sold or scrapped the car (2026) or full date in "
            "year-month-day order (2026-03-14). Required."),
        "description": _("What happened: symptoms, diagnosis, engine, gearbox. You can "
                         "write in your own language. Required."),
        "defect": _("Short name of the defect that made you sell or scrap the car. "
                    "Optional."),
        "resale_price_eur": _("Price you got when selling, in euros. Optional."),
        "repair_price_eur": _("Quoted or estimated repair cost, in euros. Optional."),
    }
    rows = "".join(f"<tr><td><code>{name}</code></td><td>{e(fields[name])}</td></tr>"
                   for name in FIELDS)
    title = _("Rules: privacy and licence")
    deed = f"https://creativecommons.org/licenses/by-sa/4.0/deed.{page.lang}"
    body = f"""<p><a href="{base}{page.lang}/">{e(_("Back to the index"))}</a></p>
<h1>{e(title)}</h1>
<h2>{e(_("Before you submit"))}</h2>
<p>{e(_("Reports are public GitHub issues. Anyone can read them, and the edit history "
        "stays visible."))}</p>
<p><strong>{e(_("Never write your licence plate, your vehicle identification number "
                "(VIN), your name, address, phone number or e-mail address. Do not "
                "upload photos of registration documents. An automated check warns "
                "about licence plates and VINs."))}</strong></p>
<p>{e(_("Write dates in year-month-day order, for example 2017-05-23, to avoid "
        "confusion between European and American date formats."))}</p>
<h2>{e(_("Licence"))}</h2>
<p>{e(_("By submitting, you release your report under the Creative Commons "
        "Attribution-ShareAlike 4.0 licence (CC BY-SA 4.0). Anyone may copy, adapt and "
        "redistribute it, also commercially, with attribution and under the same "
        "licence. This cannot be withdrawn for copies already shared."))}</p>
<p><a href="{deed}">{e(_("Read the licence summary"))}</a></p>
<h2>{e(_("How to fill in the form"))}</h2>
<p>{e(_("The form is in English. In the Cars box, fill in the values after the "
        "colons. Field names stay in English."))}</p>
<div class="table-wrap"><table><thead><tr>
<th>{e(pgettext("rules table", "Field"))}</th>
<th>{e(pgettext("rules table", "Meaning"))}</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p>{e(_("To report a second or third car, copy the block that starts with “- brand:” "
        "and paste it below the first one. One issue per GitHub account per 12 months, "
        "with up to 3 cars."))}</p>
<p><a class="button" href="{FORM_URL}">{e(_("Submit a report"))}</a></p>"""
    return layout(page, base, "rules/", f"{title} – {SITE_NAME}", body)


def check_translations():
    """Print translation completeness and stop on placeholder errors."""
    errors = []
    for lang in LANGUAGES:
        if lang == SOURCE_LANGUAGE:
            continue
        lang_errors, translated, total = translations.check(lang)
        print(f"Translations {lang}: {translated}/{total}")
        errors += lang_errors
    if errors:
        print(*errors, sep="\n")
        sys.exit(1)


def write(path, text):
    """Write a file, creating its directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    """Write all pages and reports.json to the output directory."""
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site")
    check_translations()
    reports = collect()
    for lang in LANGUAGES:
        page = Page(lang)
        write(out / lang / "index.html", render_home(page, reports, "../"))
        write(out / lang / "rules" / "index.html", render_rules(page, "../../"))
    write(out / "index.html", render_home(Page(SOURCE_LANGUAGE), reports, ""))
    write(out / "reports.json", json.dumps(reports, ensure_ascii=False, indent=1))
    print(f"Wrote {out} with {len(reports)} reports in {len(LANGUAGES)} languages")


if __name__ == "__main__":
    main()
