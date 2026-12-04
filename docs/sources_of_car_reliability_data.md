# Sources of car reliability data

This page lists common existing sources of car reliability data. It tells maintainers
what exists, how each source collects its data, and whether it could be compared with
the reports in this project or, rarely, reused. The focus is on European sources, since
the site is in English, French, German and Italian. Major UK, US and international
sources are included too.

Every link was fetched in December 2026 and resolved. Sites that refuse automated
fetching (J.D. Power, What Car?, Motor-Talk, Reddit, UTAC-OTC, NHTSA and others) were
checked in a real Chromium browser on 4 December 2026. The "Licence or reuse terms"
column records only what the linked page itself showed. "Terms not stated" means the
page was read and gave no terms. "Not checked" means the page could not be read in full
or the terms live on another page. Always check the terms again before reusing any data.
This page is not legal advice; see [licence.md](licence.md) for our own licences.

Reliability figures from different sources are not directly comparable. Inspection
statistics measure failures found at a test. Breakdown statistics measure call-outs.
Surveys measure what owners remember and choose to report. None of them measures the
defect that ended a car's life, which is what this project records.

## Official sources: periodic technical inspection

Inspection results are the largest datasets. They cover every car that is tested, so
the sample is not self-selected. The weakness is that they record defects found at a
test (lights, brakes, tyres), not major mechanical failures, and defects that are
repaired before the test are often not counted.

| Source | Country | What it measures | Method / sample | Access | Licence or reuse terms | Link |
|---|---|---|---|---|---|---|
| TÜV-Report 2027 (TÜV-Verband, with Auto Bild) | Germany | Share of cars with significant or dangerous defects at the HU, by model and age group | About 9.7 million HU inspections at TÜV test centres, July 2025 to June 2026; 200 vehicle types | Free press release and summary; full model tables via Auto Bild | Page shows "© 2026 TÜV-Verband e. V."; no reuse terms stated | [tuev-verband.de](https://www.tuev-verband.de/pressemitteilungen/tuev-report-2027) |
| TÜV-Report 2026 (same publisher, previous edition) | Germany | Same measure, previous year | About 9.5 million inspections, July 2024 to June 2025; 216 vehicle types | Free press release | Not checked | [tuev-verband.de](https://www.tuev-verband.de/pressemitteilungen/tuev-report-2026) |
| Contrôle technique statistics (OTC, part of UTAC) | France | Re-inspection ("contre-visite") rate and defect rates for light and heavy vehicles | Annual figures from all approved inspection centres: about 27.6 million light-vehicle inspections in 2025 | Ministry summary is free; the OTC site <https://www.utac-otc.com/> loads in a browser and has a "Base documentaire VL" for light vehicles, not explored further | The ministry page states "Etalab 2.0 licence (Licence Ouverte)" for its own content; terms of the OTC reports not checked | [ecologie.gouv.fr](https://www.ecologie.gouv.fr/politiques-publiques/controle-technique-vehicules) |
| Anonymised MOT tests and results (DVSA) | United Kingdom (Great Britain) | Every MOT test: make, model, odometer reading, result, reasons for failure, from 2005 | All MOT tests, one ZIP of results and one of failure items per year | Open data download | "Open Government Licence v3.0, except where otherwise stated" | [open.data.dvsa.gov.uk](https://open.data.dvsa.gov.uk/mot-anonymised/index.html) |
| Same dataset on data.gov.uk | United Kingdom | As above; the page warns that the 2018 MOT changes affect comparability | As above | Open data download | "UK Open Government Licence (OGL), version 3.0" | [data.gov.uk](https://www.data.gov.uk/dataset/e3939ef8-30c7-4ca8-9c7c-ad9475cc9b2f/anonymised-mot-tests-and-results) |
| MOT testing data for Great Britain (DVSA) | United Kingdom | Seven CSV tables: results by vehicle class, initial failures by defect category | Aggregated national tables | Free CSV | "Open Government Licence v3.0, except where otherwise stated"; Crown copyright | [gov.uk](https://www.gov.uk/government/statistical-data-sets/mot-testing-data-for-great-britain) |
| MOT history API (DVSA) | United Kingdom | Test history of one vehicle: dates, results, mileage, failure reasons, advisories | Lookup by registration | API; the DfT catalogue says an application form and an API key are required for "authorised third-party organisations" | "Open Government Licence (OGL)" per the DfT catalogue; also OGL v3.0 on the api.gov.uk page | [api.gov.uk](https://www.api.gov.uk/dvsa/mot-history-api/) |
| RDW open data (Rijksdienst voor het Wegverkeer) | Netherlands | Registered vehicles, APK (MOT) inspection data and recalls, per the RDW open data page | Government registers | Open data portal with downloads | RDW page: open data are "gratis en zonder beperking beschikbaar" (free and without restriction); the vehicle dataset is listed as CC-0 (1.0) on data.overheid.nl. The portal pages themselves state no licence | [opendata.rdw.nl](https://opendata.rdw.nl/Voertuigen/Open-Data-RDW-Gekentekende_voertuigen/m9d7-ebf2) |
| RDW open data, general information | Netherlands | Explains which datasets exist (vehicles, inspections, recalls, type approvals) | n/a | Free | "Free of charge and without restriction"; no named licence | [rdw.nl](https://www.rdw.nl/over-rdw/dienstverlening/open-data/algemene-informatie) |
| Bilprovningen statistics archive (Arkiv besiktningsstatistik) | Sweden | Inspection statistics, filterable by year and vehicle type (Personbil, Lätt lastbil, Motorcykel...) | Bilprovningen, one of the Swedish inspection companies | Free archive of reports | Not checked | [bilprovningen.se](https://www.bilprovningen.se/arkiv-besiktningsstatistik) |
| Bilprovningen results, as reported by Vi Bilägare | Sweden | Faults at periodic inspection by brand and model: model-related, environment-related and owner-related | 3.1 million cars inspected in 2012; old data, kept as an example of the method | Magazine article | Not checked | [vibilagare.se](https://www.vibilagare.se/nyheter/de-klarade-besiktningen-bast-och-samst) |

## Official sources: recalls and complaints

Recalls record safety defects that manufacturers or regulators acted on. They are a
small, biased subset of failures: only defects that are a safety risk are recalled.

| Source | Country | What it measures | Method / sample | Access | Licence or reuse terms | Link |
|---|---|---|---|---|---|---|
| NHTSA complaints API (Office of Defects Investigation) | United States | Owner complaints per make, model and year: component, free-text summary, incident date, crash and fire flags | Complaints filed by vehicle owners; one lookup returned 221 results for a 2015 Toyota Corolla | Free API, no key needed for the call tested; also a flat file | Data.gov entry: rights "public"; no licence named | [catalog.data.gov](https://catalog.data.gov/dataset/nhtsas-office-of-defects-investigation-odi-complaints-nhtsa-api) |
| NHTSA recalls and complaints flat files | United States | Recall campaigns, recall and complaint records as ZIP files | Bulk download, updated regularly | Free download | Data.gov entry: rights "public"; no licence named | [catalog.data.gov](https://catalog.data.gov/dataset/nhtsas-office-of-defects-investigation-odi-recalls-complaints-flat-file) |
| NHTSA recall lookup | United States | Open safety recalls for one vehicle, by VIN; also car seats, tyres and equipment | NHTSA recall records | Free web lookup | Not checked | [nhtsa.gov](https://www.nhtsa.gov/recalls) |
| Check if a vehicle has been recalled (DVSA, GOV.UK) | United Kingdom | Unfixed safety recalls by registration, make, model and year; registered faults reported to DVSA | Manufacturer and DVSA recall records | Free web service | "Open Government Licence v3.0, except where otherwise stated" | [gov.uk](https://www.gov.uk/check-vehicle-recall) |
| KBA recalls database and statistics | Germany | Recall actions, keeper letters, product safety investigations and deregistrations, 2020 to 2024, as charts | Kraftfahrt-Bundesamt data | Free web database and charts | Page credits "Quelle: KBA"; no licence stated | [kba.de](https://www.kba.de/DE/Themen/Marktueberwachung/Rueckrufe/rueckrufe_node.html) |
| RDW recalls register (Terugroepregister) | Netherlands | Recall actions notified to the RDW: product, defect, danger, measures | Manufacturers must notify the RDW | Open data ZIP, last updated 2022 per the listing | "CC-0 (1.0)" on data.overheid.nl | [data.overheid.nl](https://data.overheid.nl/dataset/terugroepacties-voertuigen---recalls---rdw) |
| Safety Gate (EU rapid alert system for dangerous non-food products) | European Union | Alerts and recalls; motor vehicles are one product category (first in the 2021 annual report, with recalls as the main action) | National authorities of the EU countries, Iceland, Liechtenstein and Norway | Free search portal (the page needs JavaScript) | Not checked | [ec.europa.eu](https://ec.europa.eu/safety-gate-alerts/screen/webReport) |

## Official sources: registrations and end-of-life vehicles

These count cars that left the road. They do not say why.

| Source | Country | What it measures | Method / sample | Access | Licence or reuse terms | Link |
|---|---|---|---|---|---|---|
| KBA vehicle stock and deregistrations (Bestand, Außerbetriebsetzungen) | Germany | Cars in the central register by age, brand and engine; deregistrations by brand and engine | Zentrales Fahrzeugregister, annual and quarterly | Free tables (page is marked as an archive of the vehicle statistics) | Page links to "Open Data" but states no terms | [kba.de](https://www.kba.de/DE/Statistik/Fahrzeuge/Bestand/bestand_node.html) |
| Eurostat end-of-life vehicles (ESMS metadata) | European Union | Numbers and tonnes of end-of-life vehicles and their reuse, recycling and recovery, since 2005 | Member States report by questionnaire; cars and light vans | Free via the Eurostat database | Terms not stated on the page | [ec.europa.eu](https://ec.europa.eu/eurostat/cache/metadata/en/env_waselvt_esms.htm) |
| End-of-life vehicles policy page (European Commission) | European Union | Describes the new regulation on vehicle design and end-of-life vehicles, in force from 13 August 2026 | n/a (policy) | Free | Terms not stated | [environment.ec.europa.eu](https://environment.ec.europa.eu/topics/waste-and-recycling/end-life-vehicles_en) |

## Automobile clubs and breakdown statistics

Clubs publish breakdown call-outs, a measure of failures that stop a car on the road.
They do not see failures repaired in a garage.

| Source | Country | What it measures | Method / sample | Access | Licence or reuse terms | Link |
|---|---|---|---|---|---|---|
| ADAC Pannenstatistik (methodology and results) | Germany | Breakdowns per 1,000 vehicles by model series and registration year | About 1,750 ADAC patrol drivers log each breakdown; about 50 percent of breakdowns in Germany; 158 model series in the 2026 edition; method reviewed externally | Free web page | "©2026 ADAC"; no reuse terms stated | [adac.de](https://www.adac.de/rund-ums-fahrzeug/auto-kaufen-verkaufen/gebrauchtwagenkauf/pannenstatistik/) |
| ADAC Pannenstatistik 2025 (PDF) | Germany | Breakdown index (Pannenkennziffer): petrol and diesel versus electric cars; starter battery is the most common cause | ADAC Straßenwacht data for 2024; 159 model series | Free PDF | No copyright statement visible in the file | [adac.de](https://assets.adac.de/image/upload/v1744279730/ADAC-eV/KOR/Text/PDF/Pannenstatistik_2025_final_nrmvls.pdf) |
| ACI, "Auto in panne, 11,7 milioni di italiani a piedi in un anno" (L'Automobile, 21 October 2026) | Italy | People stranded by a breakdown in one year, by cause; most common is a flat battery (4.9 million), then a punctured tyre (3.4 million); average cost 165 euro | Survey reported by the ACI magazine; no model-level data | Free article | Not checked | [lautomobile.aci.it](https://www.lautomobile.aci.it/attualita/auto-in-panne-117-milioni-di-italiani-a-piedi-in-un-anno/) |
| ACI Annuario statistico | Italy | Annual statistics on the Italian vehicle fleet | Published yearly by ACI; the site also has an "Open Data" section | Free | Not checked | [aci.gov.it](https://aci.gov.it/attivita-e-progetti/studi-e-ricerche/annuario-statistico/) |
| ÖAMTC roadside assistance 2025 | Austria | Call-outs by month, region and cause (batteries about a third, engine 22 percent, tyres 10 percent); no model-level data | 700,881 call-outs in 2025 | Free press release | Not checked | [oeamtc.at](https://www.oeamtc.at/presse/oeamtc-pannenhilfe-war-2025-mehr-als-700-000-mal-oesterreichweit-im-einsatz-84455155/print) |

## Consumer organisations and surveys

Owner surveys come closest to what this project collects, because owners report faults
that a test would never see. The samples are self-selected, mostly members of the
organisation, and the full results are often behind a paywall.

| Source | Country | What it measures | Method / sample | Access | Licence or reuse terms | Link |
|---|---|---|---|---|---|---|
| Consumer Reports, product owner surveys and predicted reliability | United States | Predicted reliability from member-reported problems | About 3 million members invited in a typical year; the Spring survey includes the Annual Auto Survey; no incentives | Methodology PDF is free; ratings need a membership | Not checked | [consumerreports.org](https://article.images.consumerreports.org/prod/content/dam/cro/corporate/Predicted%20Reliability%20Methodology) |
| Which? car reliability survey | United Kingdom | One to five star rating per model and age group; faults weighted by severity and time off the road | April to June 2025: 63,334 owners reporting on 72,470 cars | Headlines free; details for members only | Not checked | [which.co.uk](https://www.which.co.uk/reviews/new-and-used-cars/article/car-reliability/most-reliable-cars-adRx52m7zuhV) |
| Que Choisir reliability survey (with partner organisations) | France | Reliability score out of 100 per model, from 19 weighted component categories | May to July 2025: 53,796 responses, 637 vehicles, 36 brands; partners in nine other countries; cars 6 months to 12 years old | Method page is free | Not checked | [quechoisir.org](https://www.quechoisir.org/comment-nous-testons-fiabilite-auto-le-protocole-n15407/) |
| Test-Achats reliability survey | Belgium | Breakdowns, owner satisfaction and the most frequent failures by brand | Spring 2025, members of consumer associations in 10 countries; "tens of thousands" of respondents; cars 6 months to 12 years old | Partly free | Not checked | [test-achats.be](https://www.test-achats.be/mobilite/autos/news/enquete-fiabilite) |
| Altroconsumo reliability survey | Italy | Reliability index out of 100 per brand and model | May to July 2025: about 53,000 valid responses from ten countries; one answer per person, up to two cars | Article free to read | Not checked | [altroconsumo.it](https://www.altroconsumo.it/auto-e-moto/automobili/speciali/auto-piu-affidabili) |
| Auto Express Driver Power | United Kingdom | Owner satisfaction including a reliability score | Online survey of "tens of thousands" of drivers each year; no sampling details | Free articles | Not checked | [autoexpress.co.uk](https://www.autoexpress.co.uk/driver-power) |
| What Car? Reliability Survey (with MotorEasy) | United Kingdom | Number and nature of faults, repair cost and time off the road, per model; only 81 percent of faults on cars up to five years old were fixed for free | 39,332 owners reporting on 225 models from 30 brands | Free article | Not checked | [whatcar.com](https://www.whatcar.com/news/most-reliable-cars/n27337) |
| J.D. Power U.S. Vehicle Dependability Study (VDS) 2026 | United States | Problems per 100 vehicles (PP100) in 184 problem areas across nine categories, after three years of ownership | 33,268 original owners of 2023 model-year vehicles, fielded December 2024 to November 2025 | Free press release; full data paid | Not checked | [jdpower.com](https://www.jdpower.com/business/press-releases/2026-us-vehicle-dependability-study-vds/) |
| Honest John Satisfaction Index (now on Drive) | United Kingdom | Owner rating of reliability out of 10, per model | More than 6,000 owners; HonestJohn.co.uk was folded into Drive.co.uk, backed by Volkswagen Financial Services | Free article | Not checked | [drive.co.uk](https://drive.co.uk/guides/best-cars-for-reliability) |

The What Car? survey is the closest to this project: it asks owners about the cost of
each fault, not only whether one occurred.

## Warranty and insurance companies

Warranty companies see real repair claims, including cost. Their data covers only cars
that carry a warranty, usually three to ten years old.

| Source | Country | What it measures | Method / sample | Access | Licence or reuse terms | Link |
|---|---|---|---|---|---|---|
| Warrantywise Reliability Index 2024 | United Kingdom | Index from repair request frequency, vehicle age and mileage at the fault, and labour time | More than 180,000 repair requests from its own database; cars 3 to 10 years old; at least 250 warranted cars per model | Free web page | Not checked | [warrantywise.co.uk](https://www.warrantywise.co.uk/reliability-index-2024/) |

DEKRA no longer publishes its used-car report (Gebrauchtwagenreport): it was
discontinued in 2019, per
[automobile-news.de](https://www.automobile-news.de/dekra-gebrauchtwagenreport-eingestellt/)
(30 March 2026).

## Trade press and magazines

Magazines mostly repackage the sources above. They add their own tables but own the
copyright in the text.

| Source | Country | What it measures | Method / sample | Access | Licence or reuse terms | Link |
|---|---|---|---|---|---|---|
| Auto Bild, TÜV-Report 2026 tops and flops | Germany | Best and worst models per age group by rate of significant defects, with average mileage | TÜV inspection statistics; AUTO BILD adds its own tests | Free article | Not checked | [autobild.de](https://www.autobild.de/artikel/tuev-report-2026-tops-und-flops-28424531.html) |
| L'argus, cars above 200,000 km | France | Number of cars per model recorded above 200,000 km at inspection | OTC data for 2021: over 3.7 million cars above 200,000 km | Free article | Not checked | [largus.fr](https://www.largus.fr/actualite-automobile/voitures-a-plus-de-200-000-km-top-25-des-modeles-les-plus-endurants-10985393.html) |
| L'argus, most reliable cars and brands in Europe | France | Reports the Altroconsumo survey ranking | About 52,000 owners in five countries, per the article | Free article | Not checked | [largus.fr](https://www.largus.fr/actualite-automobile/fiabilite-les-voitures-et-les-marques-les-plus-fiables-en-europe-10872393.html) |
| Caradisiac, contrôle technique 2023 review | France | Re-inspection rate 19.45 percent in 2023 and the most common defects | OTC data from 6,710 approved centres | Free article | Not checked | [caradisiac.com](https://www.caradisiac.com/bilan-controle-technique-2023-la-sante-du-parc-auto-stable-207193.htm) |
| Quattroruote news | Italy | Italian car magazine; the page read is the news index, so no reliability ranking was confirmed | n/a | Free | Not checked | [quattroruote.it](https://www.quattroruote.it/news/) |
| Vi Bilägare, Bilprovningen results | Sweden | See the inspection table above | See above | Free article | Not checked | [vibilagare.se](https://www.vibilagare.se/nyheter/de-klarade-besiktningen-bast-och-samst) |

## Forums, user communities and crowd-sourced sites

These are the sources most similar to our own collection, since they hold owner stories.
Their content belongs to the site or to the posters, not to us.

| Source | Country | What it measures | Method / sample | Access | Licence or reuse terms | Link |
|---|---|---|---|---|---|---|
| CarComplaints.com | United States | Complaint patterns by vehicle, component and problem, with graphs | Complaints submitted by visitors; no verification described | Free web | "Copyright © 2000-2021", trademarks of Autobeef LLC, "All rights reserved"; full terms on a separate page, not read | [carcomplaints.com](https://www.carcomplaints.com/) |
| CarProblemZoo | United States | Statistics of problems by brand and category, model years 2001 to 2022 | Built from complaints filed with the US Department of Transportation | Free web | Terms not stated on the page read | [carproblemzoo.com](https://www.carproblemzoo.com/) |
| Fiabilité Auto | France | Ranking of 530 models from 38 manufacturers by the rate of failed-then-retested cars at inspection (2025 report) | Analysis of UTAC-OTC inspection reports, plus UK MOT data (DVSA) and Dutch APK data (RDW) | Free web | No reuse terms on the page; the only licence mentioned (CC BY-SA 4.0) applies to a third-party photo | [fiabilite-auto.com](https://fiabilite-auto.com/) |
| Autopareri | Italy | Italian car forum with sections for advice on car problems, reviews and technology | Free-form posts by members | Free web | Not checked | [autopareri.com](https://www.autopareri.com/) |
| Motor-Talk | Germany | The largest German-language car forum: "mehr als 65.842.159 Beiträgen in 788 Foren" | Free-form posts by members, one forum per brand | Free web | Not checked | [motor-talk.de](https://www.motor-talk.de/forum.html) |
| Caradisiac owner reviews (Avis) | France | Owner ratings out of 20, including a "Fiabilité" score, per model and engine; 36,657 reviews in total (for example 195 for the Peugeot 308 II) | Reviews by registered owners | Free web | Not checked | [caradisiac.com](https://www.caradisiac.com/avis/) |
| Caradisiac reliability guides (Fiches fiabilité) | France | Editorial reliability guide per model | Written by the magazine | Free web | Not checked | [caradisiac.com](https://www.caradisiac.com/fiche-fiabilite/) |

See [diseminate_in_forums.md](diseminate_in_forums.md) for the main forums of France,
Italy and Germany, and an example Reddit thread on engine reliability with 429 votes.

## Academic and open datasets

| Source | Country | What it measures | Method / sample | Access | Licence or reuse terms | Link |
|---|---|---|---|---|---|---|
| Wilson et al., "Techniques for the inference of mileage rates from MOT data" (Transportation Planning and Technology, 2013) | United Kingdom | Methods to clean MOT records and infer mileage between consecutive tests | Annual MOT data that the DfT placed in the public domain, per the abstract | Repository page with abstract | Not checked | [eprints.whiterose.ac.uk](https://eprints.whiterose.ac.uk/id/eprint/99430/) |
| CarCheckHQ Research, "UK MOT readings lower than the previous test, 2024-25" (Mendeley Data) | United Kingdom | Odometer readings that fall between back-to-back MOT tests, by mileage band, age, fuel type, make and model | 28,748,864 pairs of tests derived from DVSA anonymised data | Free download | "CC BY 4.0"; the page says it contains public sector information under the Open Government Licence v3.0 | [mendeley.com](https://data.mendeley.com/datasets/pjg48wrjy9/1) |
| BVRLA study of electric and petrol MOT failure rates, as reported by TNW | United Kingdom | MOT failure rate of electric versus petrol and diesel cars by mileage (above 120,000 miles: 16 percent versus 23.5 percent) | 47.4 million MOT tests from 2024 to 2026; the study itself was not located | News article only | Not checked | [thenextweb.com](https://thenextweb.com/news/ev-mot-failure-rates-bvrla) |
| Kaggle: NHTSA Customer Complaints | United States | Community upload of NHTSA complaint data (title only was readable) | Derived from NHTSA | Kaggle download | Not checked | [kaggle.com](https://www.kaggle.com/datasets/alshival/nhtsa-complaints) |
| Kaggle: Vehicle Failure Mileage Distribution and NHTSA | United States | Community dataset on failure mileage built on NHTSA data (title only was readable) | Derived from NHTSA | Kaggle download | Not checked | [kaggle.com](https://www.kaggle.com/datasets/abbas829/vehicle-failure-mileage-distribution-and-nhtsa) |
| Kaggle: Vehicle and Tire Recalls, 1967-Present | United States | NHTSA recall records | Published under the NHTSA organisation on Kaggle | Kaggle download | Not checked | [kaggle.com](https://www.kaggle.com/datasets/nhtsa/safety-recalls) |

## Git repositories

Few public repositories collect car reliability data. Most analyse an official dataset.
Licences were read from the GitHub API on 4 December 2026.

| Repository | What it does | Data source | Licence | Last push |
|---|---|---|---|---|
| [tcrug/car-reliability](https://github.com/tcrug/car-reliability) | A 2014 data challenge of the Twin Cities R User Group: R code and CSV files on trade-in inspection issues (engine, transmission) for the Honda Accord and other models | The Long Term Quality Index (tradeinqualityindex.com), shared by its authors; that site is now down | None stated | September 2014 |
| [Nasser-Sanchez/UK-MOT-Reliability-Analysis](https://github.com/Nasser-Sanchez/UK-MOT-Reliability-Analysis) | Pipeline and Bayesian Weibull survival model that predicts the terminal mileage of UK vehicles | DVSA MOT History API | None stated | September 2026 |
| [DonaldSimpson/uk-vehicle-reliability-dataset](https://github.com/DonaldSimpson/uk-vehicle-reliability-dataset) | Sample of UK MOT reliability statistics (first-time pass rates, defect patterns), Volvo cohorts, in Parquet | DVSA anonymised MOT data | "Evaluation only" (commercial, CarHunch) | September 2026 |
| [Daniel-Fonseca-da-Silva/car-faults-api](https://github.com/Daniel-Fonseca-da-Silva/car-faults-api) | API for a SaaS on chronic faults per make, model, year and engine, with typical cost | Not stated | Other (custom) | October 2026 |
| [dannguyen/nhtsa-complaint-data](https://github.com/dannguyen/nhtsa-complaint-data) | Scripts and a description of the NHTSA complaint files, written after the GM ignition switch case | NHTSA ODI downloads | None stated | September 2014 |

A repository without a licence grants no reuse rights by default. Only link to these.

The Nasser-Sanchez model is the closest in spirit to this project: it estimates the
mileage at which a car leaves the road. MOT data gives it a denominator, which our
data lacks.

As a clin d'œil: the tcrug repository asked in 2014 the same question this project
asks, how to find honest reliability data before buying a used car. Its data source
has since disappeared. On 4 December 2026 the maintainer of robust_auto_index wrote to
its author in [issue #1](https://github.com/tcrug/car-reliability/issues/1), "Car
reliability website from Europe", to invite a first report.

## Relevance for robust_auto_index

### How these sources differ from our data

We record, per car, the one defect that ended its life, the mileage at that point, and
the repair cost that made the owner sell or scrap it. The sources above measure
something else.

- Inspection data (TÜV, MOT, contrôle technique, APK) counts defects found at a test,
  mostly wear items. It has no repair cost and it ignores why a car was scrapped.
- Breakdown data (ADAC, ÖAMTC) counts call-outs. Starter batteries dominate, which says
  little about expensive terminal failures such as engines or gearboxes.
- Surveys (Which?, Que Choisir, Altroconsumo, Consumer Reports) give a rate per model,
  weighted by severity, but the underlying records are private.
- Recall and complaint data (NHTSA, KBA, RDW) cover safety defects only.
- Warranty data (Warrantywise) includes cost but only for insured cars of limited age.

Our data is the only source here with a terminal defect plus mileage plus repair cost
for individual cars. Its weakness is the reverse: it has no denominator, so it cannot
give a failure rate on its own (see
[reliability_data_points.md](reliability_data_points.md)).

### Datasets usable for comparison

Open data with clear terms can be downloaded and used next to our data, for example to
compare the mileage at which a component fails with MOT failure rates by age and
mileage.

- DVSA anonymised MOT data, MOT statistics tables, MOT history API (with a key) and the
  GOV.UK recall check: Open Government Licence v3.0, as stated on each page.
- RDW open data: free and without restriction per the RDW page; CC-0 (1.0) per the
  data.overheid.nl listings for the vehicle and recall datasets.
- French Ministry of Ecology page with OTC figures: Etalab 2.0 for that page. Check the
  terms of the OTC reports themselves before reusing them.
- NHTSA complaints and recalls: Data.gov lists the rights as "public" without a named
  licence. Treat the terms as unclear and check before redistributing.

Our data is CC BY-SA 4.0. ShareAlike applies to databases built from our data. Using
open data only for comparison charts or analysis, without merging it into `autos/`,
avoids mixing licences. If a comparison dataset is ever combined with ours in one
published database, check that its licence is compatible with CC BY-SA 4.0 first.
Do not assume this for sources marked "not checked".

### Warning: do not copy forum and magazine content into `autos/`

Forum posts, magazine articles, survey rankings and the tables of TÜV, ADAC, Which?,
Consumer Reports and similar publishers are protected by copyright or database rights,
and several pages above state "All rights reserved" or only a copyright line. Reddit
threads, Motor-Talk posts, CarComplaints entries and similar content also belong to the
site or the poster. None of it may be pasted into `autos/` or into a report.

The project accepts only the submitter's own text, released under CC BY-SA 4.0 by the
submitter. Anyone who reads a forum thread and files a report must describe their own
car in their own words. See [privacy_issues.md](privacy_issues.md) and
[licence.md](licence.md). Facts such as a published failure rate may be cited with a
link in documentation, but the source's text, tables and charts may not be copied.
