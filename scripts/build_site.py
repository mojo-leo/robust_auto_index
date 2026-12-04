"""Build the static GitHub Pages site from autos/**/*.yaml.

Usage: python scripts/build_site.py [OUTPUT_DIR]   (default: _site)
Writes index.html and reports.json (all reports, CC BY-SA 4.0).
"""

import html
import json
import os
import pathlib
import statistics
import sys

from common import ROOT, load_file, model_files, to_jsonable

REPO = os.environ.get("GITHUB_REPOSITORY", "mojo-leo/robust_auto_index")
REPO_URL = f"https://github.com/{REPO}"
FORM_URL = f"{REPO_URL}/issues/new?template=car_report.yml"

CSS = """
:root { --bg:#fbfaf8; --fg:#1f2328; --muted:#5f6670; --line:#dcd9d3; --accent:#1d5fa8; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#16181b; --fg:#e6e6e3; --muted:#a0a4aa; --line:#33373c; --accent:#7fb2ec; }
}
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--fg);
  font:16px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; }
main { max-width:1100px; margin:0 auto; padding:24px 16px 64px; }
h1 { font-size:1.8rem; margin:0 0 4px; } h2 { margin-top:40px; font-size:1.25rem; }
p.lead { color:var(--muted); margin-top:0; max-width:70ch; }
a { color:var(--accent); }
a.button { display:inline-block; padding:8px 14px; border:1px solid var(--accent);
  border-radius:6px; text-decoration:none; font-weight:600; }
.table-wrap { overflow-x:auto; }
table { border-collapse:collapse; width:100%; font-size:0.95rem; }
th, td { text-align:left; padding:6px 8px; border-bottom:1px solid var(--line);
  vertical-align:top; }
th { color:var(--muted); font-weight:600; }
td.num, th.num { text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap; }
footer { margin-top:48px; color:var(--muted); font-size:0.9rem; }
"""


def fmt(value, suffix=""):
    """Format an integer with thin thousands separators, or a dash."""
    if value is None:
        return "–"
    return f"{value:,}".replace(",", " ") + suffix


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


def render(reports):
    """Render the index page.

    Parameters
    ----------
    reports : list of dict
        Output of collect().

    Returns
    -------
    str
        Complete HTML document.
    """
    e = html.escape
    models = {}
    for r in reports:
        models.setdefault((r["brand"], r["model"]), []).append(r)
    model_rows = []
    for (brand, model), items in sorted(models.items()):
        kms = [r["max_km"] for r in items]
        model_rows.append(
            f"<tr><td>{e(brand)}</td><td>{e(model)}</td>"
            f"<td class=num>{len(items)}</td>"
            f"<td class=num>{fmt(int(statistics.median(kms)), ' km')}</td>"
            f"<td><a href='{REPO_URL}/blob/main/{e(items[0]['file'])}'>data</a></td></tr>")
    report_rows = []
    for r in sorted(reports, key=lambda r: (r["brand"], r["model"], r["max_km"])):
        issue = (f"<a href='{REPO_URL}/issues/{int(r['issue'])}'>#{int(r['issue'])}</a>"
                 if r.get("issue") else "")
        report_rows.append(
            f"<tr><td>{e(r['brand'])} {e(r['model'])}</td>"
            f"<td class=num>{e(str(r['first_registration']))}</td>"
            f"<td class=num>{fmt(r['max_km'], ' km')}</td><td>{e(r.get('defect', '–'))}</td>"
            f"<td class=num>{fmt(r.get('repair_price_eur'), ' €')}</td>"
            f"<td class=num>{fmt(r.get('resale_price_eur'), ' €')}</td>"
            f"<td>{e(r['description'])}</td><td>{issue}</td></tr>")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Robust Auto Index</title><style>{CSS}</style></head>
<body><main>
<h1>Robust Auto Index</h1>
<p class="lead">Car owners report how far their car went and the defect that made them
sell or scrap it. {len(reports)} reports on {len(models)} models so far.
Small numbers: read individual reports, not averages.</p>
<p><a class="button" href="{FORM_URL}">Submit a report</a>
&nbsp; <a href="{REPO_URL}/blob/main/docs/privacy_issues.md">Privacy rules</a>
&nbsp; <a href="reports.json">Download data (JSON)</a></p>
<h2>Models</h2>
<div class="table-wrap"><table><thead><tr><th>Brand</th><th>Model</th>
<th class=num>Reports</th><th class=num>Median km</th><th>Source</th></tr></thead>
<tbody>{''.join(model_rows)}</tbody></table></div>
<h2>All reports</h2>
<div class="table-wrap"><table><thead><tr><th>Car</th><th class=num>First reg.</th>
<th class=num>Km</th>
<th>Defect</th><th class=num>Repair</th><th class=num>Resale</th><th>Description</th>
<th>Issue</th></tr></thead><tbody>{''.join(report_rows)}</tbody></table></div>
<footer>Data released under
<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>
by robust_auto_index contributors. Source: <a href="{REPO_URL}">{e(REPO)}</a>.</footer>
</main></body></html>
"""


def main():
    """Write index.html and reports.json to the output directory."""
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site")
    out.mkdir(parents=True, exist_ok=True)
    reports = collect()
    (out / "index.html").write_text(render(reports), encoding="utf-8")
    (out / "reports.json").write_text(
        json.dumps(reports, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Wrote {out} with {len(reports)} reports")


if __name__ == "__main__":
    main()
