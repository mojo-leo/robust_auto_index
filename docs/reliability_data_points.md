# Data points for estimating reliability (schema v2 proposal)

This document is a proposal, not a specification. Schema v1 stays as it is: each model
file is an append-only YAML list with the required fields `brand`, `model`, `max_km`,
`defect`, `description` and the optional fields `resale_price_eur`, `repair_price_eur`,
`submitted`, `issue`. The ideas below are candidates for a later v2. Nothing here
changes what maintainers accept today.

## What a reliability index needs

Schema v1 records one thing: the defect that ended ownership. That is useful as a
catalogue of expensive failures, but it cannot answer the question "how likely is this
model to reach 250,000 km without a major failure?". To answer it, three kinds of
information are needed.

**Exposure.** For every car, how much it was used: kilometres driven and years in
service. A model with 10 reported failures out of 12 reports is very different from one
with 10 failures out of 500 reports. Without cars that did not fail, there is no
denominator.

**Failure events.** Which component failed, at what kilometres and age, and what it
cost. One car can have several events over its life. v1 stores only the last one.

**Censoring.** Many cars have not failed yet, or were sold or scrapped without a major
defect. Such a car is a right-censored observation: we only know it lasted at least this
long. Dropping these cars would make every model look worse than it is. Keeping them
lets the site use survival-analysis methods, for example a Kaplan-Meier curve, which
estimates the share of cars still free of a major failure at each km (or age) threshold.
In plain terms: at each distance, count how many cars were still being observed and how
many failed there, and multiply the survival fractions step by step. Cars that leave
the data without failing are counted until they leave and then simply stop counting.

With these fields the site could show, per model and engine code: the share of cars
that reached 100,000, 200,000 and 300,000 km without a major failure, the most common
failing components, and the median repair cost, always with the number of cars behind
each figure.

## Candidate data points

Burden is the effort for the person filling in the form. Privacy risk follows
`docs/privacy_issues.md`. No field below may hold a licence plate, a VIN or an exact
address. Where a field is a number that could narrow down a person (exact dates), the
proposal uses years or bands.

### Vehicle identification at type level

Reliability depends on engine code and build period more than on badge. The Renault
1.6 dCi (R9M) is fitted to the Trafic III, Talento, Vivaro B, NV300 and Espace V, and a
cracked cylinder block affected builds from 10.12.2014 to 19.03.2018. These fields make
such groups visible.

| Field | Type | Example | Why it helps | Burden | Privacy |
|---|---|---|---|---|---|
| `generation` | string | `III` or `X82` | Groups cars by platform | low | low |
| `date_first_registration` | `YYYY` or `YYYY-MM-DD` | `2016-03-14` | Build period; age at failure. **Required since v1** | low | low |
| `build_month` | string `YYYY-MM` | `2015-06` | Needed for dated recalls like the R9M block; optional | medium | low |
| `engine_code` | string | `R9M` | Best single predictor of engine reliability | medium | low |
| `displacement_cc` | integer | `1598` | Fallback when the code is unknown | low | low |
| `power_kw` | integer | `88` | Separates tuning variants of one engine | low | low |
| `fuel` | enum | `diesel` | Diesel, petrol, hybrid, PHEV, BEV, LPG, CNG | low | low |
| `gearbox_type` | enum | `manual` | `manual`, `automatic_torque`, `dct`, `cvt`, `amt`, `single_speed` | low | low |
| `gearbox_code` | string | `PF6` | Gearbox families have their own faults | high | low |
| `euro_norm` | enum | `euro6` | Proxy for emissions hardware (DPF, EGR, SCR) | low | low |
| `body_variant` | string | `van_l2h1` | Vans and estates see different loads | low | low |

Engine code is the highest-value field but many owners do not know it, and it is not a
field of the registration document. It is on a label in the engine bay or on service
invoices, and sometimes inside the D.2 variant code (the Fiat Talento variant `AR9M`
contains the engine code R9M). The form should link to a help page and accept
"unknown".

### Usage

| Field | Type | Example | Why it helps | Burden | Privacy |
|---|---|---|---|---|---|
| `owned_from_km` | integer | `45000` | Lets us split a car's life across owners | low | low |
| `owned_to_km` | integer | `230000` | Same as `max_km`; kept for clarity | low | low |
| `ownership_years` | number | `6.5` | Exposure in time, not only km | low | low |
| `km_per_year_band` | enum | `15-25k` | Short-trip cars age differently | low | low |
| `usage_profile` | list of enum | `[motorway, towing]` | `short_trips`, `mixed`, `motorway`, `towing`, `commercial`, `taxi_ride_hailing` | low | low |
| `climate_region` | enum | `north_cold_salted` | Rust and battery wear; country level only | low | low |
| `previous_use` | enum | `fleet` | `private`, `fleet`, `rental`, `unknown` | low | low |

Do not store a city or postcode. The country (ISO code) is enough, and a coarse region
class such as `alpine`, `mediterranean`, `salted_roads` can be derived from it or
chosen by the user.

### Maintenance

| Field | Type | Example | Why it helps | Burden | Privacy |
|---|---|---|---|---|---|
| `service_history` | enum | `complete` | `complete`, `partial`, `none`, `unknown`; tests whether failures follow neglect | low | low |
| `service_by` | enum | `independent` | `dealer`, `independent`, `self`, `mixed` | low | low |
| `oil_change_interval_km` | integer | `15000` | Strongly linked to turbo and timing chain wear | medium | low |

Garage names are out of scope (they could identify the owner and defame a business).

### Events

One car can have many events. This is the core of v2. See the next section for the
`component` vocabulary.

| Field | Type | Example | Why it helps | Burden | Privacy |
|---|---|---|---|---|---|
| `events[].component` | enum | `injectors` | Comparable across languages | low | low |
| `events[].km` | integer | `210000` | Failure distance, the key survival variable | low | low |
| `events[].age_years` | number | `7` | Age at failure; useful when km is unknown | low | low |
| `events[].severity` | enum | `immobilised` | `minor`, `repair_needed`, `immobilised`, `total_loss` | low | low |
| `events[].cost_eur` | integer | `3000` | Cost of the repair or the quote | medium | low |
| `events[].coverage` | enum | `owner_paid` | `owner_paid`, `warranty`, `goodwill`, `recall`, `insurance` | low | low |
| `events[].repaired` | boolean | `false` | A quote not carried out differs from a paid repair | low | low |
| `events[].description` | string | free text | Context and nuance | medium | low |

A "major failure" for the index can be defined as an event with
`severity` in (`immobilised`, `total_loss`) or `cost_eur` above a stated threshold
(for example 1,500 EUR). The threshold should be shown on the site.

### Outcome

| Field | Type | Example | Why it helps | Burden | Privacy |
|---|---|---|---|---|---|
| `outcome` | enum | `sold_due_to_defect` | See below; defines censoring | low | low |
| `date_sold` | `YYYY` or `YYYY-MM-DD` | `2024` | Time of sale or scrapping. **Required since v1** | low | low |

Values of `outcome`: `still_owned`, `sold_no_major_defect`, `sold_due_to_defect`,
`scrapped_due_to_defect`, `scrapped_other`, `accident_write_off`, `stolen`. Cars that
ended in an accident or theft are censored, not failures.

### Price data

| Field | Type | Example | Why it helps | Burden | Privacy |
|---|---|---|---|---|---|
| `purchase_price_eur` | integer | `14500` | Lets us compute value loss | low | low |
| `purchase_km` | integer | `45000` | Same as `owned_from_km` | low | low |
| `resale_price_eur` | integer | `2300` | Already in v1 | low | low |
| `repair_price_eur` | integer | `3000` | Already in v1; superseded by `events[].cost_eur` | low | low |

Prices are optional. Purchase and resale prices over several years could be linked to a
person if combined with exact dates, which is why dates stay at year level.

## Controlled vocabulary for components

A fixed list lets a report in German ("Einspritzdüsen undicht") and one in French
("injecteurs qui fuient") count toward the same category. The `component` field takes
one of these values. A free-text `description` stays alongside it, and `other` is
always allowed.

| Value | Covers |
|---|---|
| `engine_block_head` | Cylinder block, cylinder head, head gasket, pistons, bearings |
| `timing` | Timing chain or belt, tensioners, guides |
| `turbo` | Turbocharger, actuator, intercooler hoses |
| `injectors` | Injectors, injection pump, high-pressure rail |
| `egr` | EGR valve and cooler |
| `dpf` | Diesel or petrol particulate filter |
| `adblue_scr` | AdBlue pump, tank, sensors, SCR catalyst |
| `clutch_flywheel` | Clutch, dual-mass flywheel, release bearing |
| `gearbox_manual` | Manual gearbox, bearings, synchronisers, shift linkage |
| `gearbox_automatic` | Torque converter, DCT, CVT, AMT, mechatronics |
| `electrics` | Wiring, starter, alternator, sensors, lighting |
| `electronics` | Control units, infotainment, driver assistance, displays |
| `battery_12v` | 12 V battery and its charging |
| `battery_traction` | High-voltage battery, charger, inverter, motor (EV and hybrid) |
| `suspension_steering` | Springs, dampers, bushes, steering rack, wheel bearings |
| `brakes` | Pads, discs, callipers, ABS hardware |
| `rust_body` | Corrosion, structural rust, doors, seals, water ingress |
| `air_conditioning` | Compressor, condenser, heating |
| `cooling` | Radiator, water pump, thermostat, coolant leaks |
| `fuel_system` | Tank, low-pressure pump, fuel lines |
| `other` | Anything else; describe it in the free text |

The list is deliberately coarse. Sub-components (for example "R9M cracked block") belong
in the free text or in a later `sub_component` field once enough reports exist.

## Proposed v2 YAML example

Both entries are illustrative. The second one is fictitious and only shows how a car
with no major defect is recorded (a censored observation).

```yaml
# Entry 1: maintainer's example, adapted to the v2 layout. Only known values are
# filled in; the owner adds the others (first registration year, engine code...).
- brand: Ford
  model: Tourneo Connect
  max_km: 230000
  date_first_registration: 2017
  date_sold: 2026
  defect: Leaking injectors
  description: Sold because the repair quote was higher than the resale price.
  resale_price_eur: 2300
  repair_price_eur: 3000
  # v2 additions
  engine_code: unknown
  fuel: diesel
  outcome: sold_due_to_defect
  events:
    - component: injectors
      km: 230000
      severity: repair_needed
      cost_eur: 3000
      coverage: owner_paid
      repaired: false
      description: Injectors leaking; repair quoted at 3,000 EUR, not carried out.

# Entry 2: FICTITIOUS example, car still running with no major defect
- brand: Example
  model: Sample Estate
  max_km: 140000
  description: Fictitious record. Still owned, only wear items replaced.
  date_first_registration: 2018
  engine_code: unknown
  fuel: petrol
  gearbox_type: manual
  usage_profile: [motorway]
  km_per_year_band: 15-25k
  service_history: complete
  outcome: still_owned
  events:
    - component: brakes
      km: 90000
      severity: minor
      cost_eur: 350
      coverage: owner_paid
      repaired: true
      description: Pads and discs replaced.
```

For the second entry, `max_km: 140000` is read as "observed without major failure up
to 140,000 km". Since `defect` became optional in v1, such a car is recorded simply by
leaving `defect` out. A car that is still owned cannot be reported in v1, because
`date_sold` is required; v2 would make it optional when `outcome` is `still_owned`.

## Priorities

Fields to add first, ordered by value for effort:

1. `outcome` (including `still_owned`). It turns v1 from a list of failures into data
   that can express censoring. Low burden.
2. `date_first_registration` (done: required in v1). It gives age, and the build period
   that separates good and bad batches.
3. `engine_code` (accept `unknown`). The strongest single grouping variable. Medium
   burden, mitigated by a help text.
4. `fuel` and `gearbox_type`. Cheap, and they split models into meaningful groups.
5. `events[].component`, `events[].km`, `events[].cost_eur`. The controlled
   vocabulary makes cross-language counts possible. Start with a list of one event, as
   in v1, then allow several.
6. `service_history`. One question, and it helps separate neglect from design faults.
7. `usage_profile` and `km_per_year_band`. Low burden, useful context for wear.
8. Healthy cars: done in v1, `defect` is optional.

Leave out for now:

- `build_month`, `gearbox_code`, `oil_change_interval_km`: high burden, low response
  rate; the free text can carry them for the few who know.
- `purchase_price_eur`: useful for economics but not for reliability.
- Garage names, exact dates, postcode, plate, VIN: privacy risk, and no benefit that
  year-level fields do not already give.
- Any rating such as "satisfaction 1 to 5". It is subjective and not comparable.

## Biases and limits

- **Selection bias.** People with a problem are more likely to report. Without a
  prompt aimed at owners of healthy cars, failure rates will look too high.
- **Survivorship bias.** v1 sees only the defect that ended ownership. Cars that were
  fixed and kept are missing unless the events list is used.
- **Unequal volume.** Popular models will have many reports, rare ones very few. A
  small n gives wide uncertainty.
- **Self-reported data.** Engine codes, costs and diagnoses can be wrong. Reports are
  not verified.
- **Duplicates and manipulation.** A brand fan or critic could submit many entries.
  Maintainers should watch for repeated texts and sudden spikes.
- **Market mix.** Cars sold in one country differ from those in another (engines,
  climate, fleet use), so aggregated European figures can mislead.
- **Age confounds km.** A 5-year-old car with 200,000 km is a different case from a
  15-year-old one with the same km.

How the site should present results:

- Always show n next to every figure ("12 of 40 cars").
- Do not show a single score, rank or colour grade below a minimum n (for example 30
  cars per model and engine group). Show "not enough data" instead.
- Show intervals or at least state that small samples are uncertain.
- Group by engine code and build period when the data allows, not only by badge.
- Link every aggregate to the underlying raw reports.
- State the definition of "major failure" and the data collection method on the page.
- Say plainly that the index is not representative of all cars on the road.

## Existing sources to compare with

These are listed so that the index can be compared with them. Figures are not quoted
here; consult each source directly.

- ADAC Pannenstatistik: breakdowns attended by the German ADAC roadside service,
  grouped by model and age, relative to the number of registered cars.
- TÜV Report (Germany): share of cars with significant defects at the mandatory
  periodic inspection, by model and age band.
- DEKRA Used Car Report: defect rates found in DEKRA inspections of used cars, by
  model and mileage band.
- Auto Plus (France) reliability rankings: based on reader surveys and editorial
  assessment of fault frequency by model.
- L'argus (France) reliability data: used-car expertise and owner feedback on known
  defects by model.
- Caradisiac (France) fiabilité: editorial and community-based summaries of common
  faults by model and engine.
- Quattroruote (Italy): the magazine's reliability and ownership assessments; check
  the publication for method details.
- What Car? Reliability Survey (UK): owner survey on faults in the previous year,
  with breakdown by manufacturer and model.
- Consumer Reports (US): annual member survey of problems across trouble spots,
  producing predicted reliability scores.

Methods differ (breakdowns, inspections, surveys), so none of them is directly
comparable to a survival-based index; the site should explain which question each
answers.
