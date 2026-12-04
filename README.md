# Robust Auto Index

The goal of this website is to collect user-submitted data about issues people had with
their car: which defect made them sell or scrap it, at what mileage, and what the
repair would have cost. Put together, these reports show which brands, models and
engines are robust, and which problems come back again and again.

Website: https://mojo-leo.github.io/robust_auto_index/

## Submit a report

Open a [car report issue](https://github.com/mojo-leo/robust_auto_index/issues/new?template=car_report.yml)
and fill in the form. You need a GitHub account. You must agree to release your report
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

One issue can report up to 3 cars. To keep automated submissions out, each GitHub
account can open one report issue per 12 months; to add a car later, edit your issue. A
workflow closes further issues with a link to the earlier one. Issues flagged by the
privacy check do not count, so you can resubmit a clean version. Maintainers are
exempt.

Issues are public. Never write your licence plate, VIN, name or contact details. An
automated check warns about licence plates and VINs. See
[docs/privacy_issues.md](docs/privacy_issues.md).

Example: a Ford Tourneo Connect (first registered in 2017) sold in 2026 at 230,000 km
for 2,300 EUR because of leaking injectors that would have cost 3,000 EUR to repair:
[autos/ford/tourneo_connect/ford_tourneo_connect.yaml](autos/ford/tourneo_connect/ford_tourneo_connect.yaml).

## Documentation

- [Data specification (YAML files)](docs/data_specification_yaml_files.md)
- [Directory structure](docs/directory_structure.md)
- [Licence and privacy](docs/privacy_issues.md)
- [Removal requests](docs/removal_requests.md)
- [Data points for a reliability index (proposal)](docs/reliability_data_points.md)
- [Website user interface](docs/website_user_interface.md)
- [Website internationalisation](docs/website_internationalisation.md)
- [Licence](docs/licence.md)
- [Sources of car reliability data](docs/sources_of_car_reliability_data.md)
- [Disseminate in car forums (plan)](docs/diseminate_in_forums.md)

## For maintainers

```sh
pip install -r requirements.txt
gh issue view 12 --json body --jq .body > /tmp/body.md
python scripts/check_issue.py /tmp/body.md                # 1 to 3 valid cars?
python scripts/issue_to_yaml.py /tmp/body.md --issue 12   # appends each car
python scripts/privacy_check.py autos/*/*/*.yaml
python scripts/validate_data.py
python scripts/build_site.py                              # writes _site/
```

Translations (German, French, Italian) are gettext files in `locales/`. After changing
a text in `scripts/build_site.py`:

```sh
pybabel extract -F babel.cfg -c TRANSLATORS: --add-location=file --sort-output -w 88 \
  -o locales/site.pot .
pybabel update -i locales/site.pot -d locales -D site -w 88
python scripts/translations.py                            # completeness and errors
```

The workflow `.github/workflows/pages.yml` validates the data and publishes the site on
every push to `main`. In the repository settings, set Pages > Source to
"GitHub Actions".

## Licence

- Software (`scripts/`, `.github/`): MIT, see [LICENSE](LICENSE).
- Data (`autos/`) and documentation (`docs/`): CC BY-SA 4.0, see
  [autos/LICENSE.md](autos/LICENSE.md).

Why two licences: [docs/licence.md](docs/licence.md).
