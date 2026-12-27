# MH370 Search Review

[![CI](https://github.com/frinck/mh370-search-review/actions/workflows/ci.yml/badge.svg)](https://github.com/frinck/mh370-search-review/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**English** · [简体中文](README.zh-CN.md) · [Satellite data](#satellite-data) · [Simulation plan](#simulation-plan) · [First audit](#first-audit) · [90-day pilot](#90-day-pilot) · [Contribute](#contribute)

**An independent research proposal to narrow the search for MH370 by combining flight simulation, ocean drift modeling and AI-assisted review of survey evidence.**

On 8 March 2014, Malaysia Airlines flight MH370 disappeared on its way from Kuala Lumpur to Beijing with 239 people aboard. More than twelve years later, [Malaysia announced a renewed search in the southern Indian Ocean][restart]. For families still waiting for answers, the distinction between an observation and a discovery matters.

Two questions guide the project. **Which areas remain plausible when satellite signals, aircraft performance and debris drift are considered together? Which of those areas have been examined well enough to reduce their priority?** We use physics to constrain the possibilities and test AI on tasks where its mistakes can be measured.

> **Status · 21 December 2026**
>
> **[Start with the 14-day search plan](SEARCH-PLAN.md)** · [13 satellite records with source pages](satcom-review.csv)
>
> **[First results and reproducible code](PILOT.md)** · We checked 94 satellite receptions and 20 survey report rows. A simplified scan retained 343 of 1,066 combinations after a phone-call check. Early-flight errors still exceed our criteria. No search area is ranked. Original sonar review, drift modeling and independent AI evaluation remain open. No official affiliation or confirmed sponsor.

## Why revisit the records?

A dark patch in a sonar mosaic could be an acoustic shadow. It could also be a blank in the exported image. A later pass from another direction may have covered the same ground. The decisions are different in each case. One calls for another viewing angle, one for a better file, and one for checking whether the question was already resolved.

One useful product would be a record that lets another person follow that decision back to the evidence. Even a finding that an apparent gap was already covered could prevent duplicate work.

### Search history

| Period | What the record establishes | Implication for this project |
| --- | --- | --- |
| March 2014 | [Malaysia’s investigation][malaysia] and [satellite analysis][ashton] describe the loss of routine tracking and subsequent satellite communications. | Several paths fit the observations. The last satellite range arc is a constraint on position at a particular time. |
| July 2015 | A right flaperon recovered on Réunion was [confirmed to belong to MH370][debris]. | A recovery location and date help test drift models. The aircraft did not necessarily enter the water near the recovery site. |
| 2014–January 2017 | The [Australian-led underwater search][operations] covered over 120,000 km². Analysts flagged 661 areas of interest, investigated 82 more closely and found four shipwrecks. | Previous teams already screened this material extensively. A new method must demonstrate an improvement. |
| January–May 2018 | [Ocean Infinity extended the search][history], bringing the cumulative area close to 200,000 km². | This total includes the earlier campaign. Preserve footprints and dates before combining areas. |
| March 2022 | [Geoscience Australia][review] revisited a specific area and considered an aircraft debris field highly unlikely in the data it examined. | This provides a documented case for testing our interpretation of historical coverage. |
| March 2025–January 2026 | [Malaysia’s transport ministry][update] reported about 7,571 km² surveyed in the defined area during 28 operational days after the agreement was signed. | The ministry also noted earlier survey activity. The published figure alone cannot establish which historical gaps were revisited. |
| December 2026 | [Malaysia reported a restart on 6 December][restart] with 60 days of operations planned in stages, subject to weather and sea conditions. | Planned work stays separate from completed, documented sonar passes. |

## Research

Each method constrains a different part of the problem. The references below explain which results we would try to reproduce first.

| Field and prior work | What we can use | What remains uncertain |
| --- | --- | --- |
| Flight reconstruction · [Ashton et al.][ashton] and [Bayesian Methods in the Search for MH370][bayes] | Satellite timing constrains range. Frequency shifts help test motion. The Bayesian study checked its approach on six flights with known tracks. | Satellite calibration, flight dynamics and the final descent affect the result. A plausible track does not fix the impact point. |
| Debris drift · [CSIRO’s four reports][drift] and the [First Principles Review][flight] | Test whether simulated debris reaches observed regions at plausible times. Account for the drift characteristics of each part. | Winds, currents and the likelihood of finding debris on a beach vary. Some published probability maps already include drift and prior search outcomes. |
| Historical coverage · [ATSB operational report, pp. 86–96][operations] and a [community mapping project][community] | Compare original survey definitions with approximate footprints derived from rendered maps. | Simplifying a map outline can erase small holes. A ship track or visible map pixel cannot establish detection quality. |
| Computer vision · [AI4Shipwrecks study][benchmark] and [dataset][dataset] | The study reports 286 labeled side-scan images from 28 Lake Huron wrecks. Use them to test image handling and evaluation by site. | Deep-ocean terrain, sensors and scattered aircraft debris differ. A score on shipwreck images cannot estimate MH370 detection probability. |

**Our proposed contribution** is to show how a location hypothesis changes when individual observations or survey passes are removed, and to measure whether AI helps reviewers make those checks. For every ranked observation, a reviewer should be able to see the original data, why it was flagged, competing explanations and what could disprove it.

## Satellite data

Two types of satellite evidence matter here, and they operate on different timelines.

| Evidence | What it records | How we would test it |
| --- | --- | --- |
| Inmarsat communications | The aircraft terminal exchanged signals with a ground station via satellite. Burst timing offset (BTO) helps estimate distance. Burst frequency offset (BFO) helps test motion. | Reproduce the published range calculations. Compare each simulated track with both timing and frequency measurements. |
| Earth observation imagery | A satellite photographed the ocean surface after the disappearance. A floating object may already have drifted far from its origin. | Check image quality and capture time. Compare possible objects against independently simulated drift. Preserve uncertain identifications. |

### Why the seventh arc matters

At a chosen altitude, positions at the same distance from a satellite form a ring around the Earth. Aircraft speed and earlier observations limit the reachable portion of each ring. The **seventh arc** is the final such constraint used in the search. It does not tell us where the aircraft crossed it or how far it traveled afterward.

For the first reproducibility test, use [Ashton et al., Tables 1–4 and 6][ashtonpdf] to audit message types, timestamps and clock corrections. For example, the authors adjust the 00:19:29 UTC log-on request from 23,000 to 18,400 microseconds. Applying that correction twice would change the inferred range. Keep the raw value, the corrected value and the reason for each adjustment in separate fields.

## Simulation plan

The long-term objective is a map showing where different models agree, where they disagree and what evidence would change a search decision. Keep the estimated aircraft position at the last transmission, possible impact points and seabed observations in distinct layers.

1. **Reconstruct the flight.** Start at the last reliable radar observation with its uncertainty. Sample many possible tracks with a particle filter, a form of Monte Carlo simulation. Vary heading changes, airspeed, altitude, wind and fuel use. Compare predicted timing and frequency offsets against each usable message. Account for the satellite’s motion, Doppler compensation, clock drift and log-on transients. Publish residuals at every timestamp. Compare timing alone against timing plus frequency.
2. **Model the final minutes.** Carry each surviving track beyond the final measurement under separate scenarios, including a rapid descent and a longer glide. Vary altitude, rate of descent and turn assumptions within defensible performance limits. Compare the resulting distance distributions with the [published end-of-flight simulations][flight]. Label assumptions lacking public validation.
3. **Simulate drift forward.** Release virtual debris from candidate impact areas into historical ocean currents. Vary wind exposure, waves, buoyancy, beaching and recovery delays by object type. Fit on a subset of confirmed finds, then test whether the model predicts a withheld arrival region and time window. Treat beaches with little search effort differently from intensively surveyed coasts.
4. **Check historical satellite photographs separately.** Analysts examined [four Pléiades images from 23 March 2014][imagery]. Some objects appeared man-made, but none could be attributed to MH370 from those images. If licensed scenes are available, use image analysis to flag objects and compare them with simulated drift on the capture date. Test how results change when all image candidates are excluded.
5. **Apply underwater search evidence.** Match candidate areas to dated swaths and resurvey records. Test different detection assumptions for steep terrain, shadowing and repeat views. A sonar anomaly score can order an expert’s queue. It cannot establish the aircraft’s identity.

**Validation comes before ranking.** First reproduce published ranges and check an earlier segment with known positions. Where data permit, hide observations on comparable flights and measure how often their true positions fall inside predicted regions. Report results by flight. If calibration fails or critical inputs are unavailable, release sensitivity plots and unresolved questions only.

## First audit

The [2022 review][review] concerned a 40-nautical-mile radius around a proposed position. Of roughly 17,000 km² requested, about 4,900 km² had high-resolution Phase 2 imagery available to that review. The reviewers lacked access to Ocean Infinity’s 2018 data and excluded coarse shipborne mapping. The difference between those two areas cannot be interpreted as unsearched seabed.

### Check the published figures

Open [Tables 1 and 2 on page 6][tables] and [Table 3 on page 8][coverage]. The following checks use the 20 detail rows, excluding the total. They can be repeated without software or API access.

| Check | Reproduction | Interpretation |
| --- | --- | --- |
| Inventory · 3 rows | 81,100 + 130 + 85 = **81,315 files**. The report describes about 3 TB. | This is the subset reviewed in 2022. File counts do not measure unique area. |
| Observations · 11 rows | Count the distinct line names. There are **8**. The lines `Z2L8N`, `Z2L2S` and `Z2L24` each appear twice. | A single line can contain multiple observations. Keep `Z2L24N` separate from `Z2L24`. The independent reviewer considered all 11 unlikely to be aircraft debris. |
| Coverage · 6 rows | 1.57 + 5.37 + 0.17 + 8.44 + 8.33 = **23.88 km²** of reported gaps. Another **48.91 km²** had data with lower detection confidence. | Together these give **72.79 km²**. The same total splits by reporting date into 71.22 previously known and 1.57 newly recorded. It is not a present-day search target. |

**An unresolved question.** The methods paragraph on page 6 describes 10 cm side-scan data. Table 1 lists a 1 m side-scan product from *Fugro Equator*. These could represent different processing levels. A 10 m feature would span 100 or 10 pixels at those respective spacings. Check the source file and survey metadata before selecting a model scale.

### First record to trace

| Field | Working entry |
| --- | --- |
| Source | [Table 2][tables], line `Z2L8N`, contacts `GA_01` and `GA_10` |
| Published interpretation | Both likely geological. Their shared line makes this a useful test of record matching. |
| Missing evidence | Original file identifiers, sensor, pass time, georeferencing, quality mask and subsequent passes |
| Decision | Use for data tracing only. Keep the known labels out of blind evaluation. |

## Data access

- **Available for document review.** The reports above and [Australia’s release notes][release] explain the survey design. Record the edition, page, table, units and geographic scope with each claim.
- **Proposed environmental inputs.** Investigate [ERA5 winds at flight levels][era] and [GLORYS12 ocean currents][ocean] for the relevant historical periods. Record versions, spatial and time resolution, and test alternative conditions. Wind at the sea surface and wave drift need separate inputs.
- **Catalogued for orientation.** The [5 m overview][overview] combines four overlapping layers. Its metadata lists CC BY 4.0. Use the publisher’s attribution and retain the individual layers.
- **Required for detailed review.** The [Phase 2 raw and processed catalog][raw] describes higher-resolution data. Start with [AusSeabed][portal] and its [download guidance][faq]. Retrieval of `Z2L8N` remains unverified. Check usage terms for each product before sharing files or sending them to a service.
- **Still needed.** Pass-level records from later searches, independent labels and expert review. Track “unavailable to us” separately from “surveyed with poor visibility” and “confirmed data gap.”

## 90-day pilot

This is a proposed schedule from kickoff. Work can stop at any stage. The pilot tests feasibility on small samples. The full simulation program will take additional data and validation.

| Days | Work and proposed methods | Deliverable and decision |
| --- | --- | --- |
| 1–14 | Compare manual and model-assisted extraction on the 20 public rows. Check citations, units, missing qualifications, minutes and API cost. Trace `Z2L8N` and independently verify the satellite inputs. | An evidence register and discrepancy log. Use these known examples for development. Reserve unseen report sections for evaluation. |
| 15–35 | Compare timing and frequency fits on a known flight segment. If sonar is available, reconstruct up to 10 km² in GIS. Keep each pass, mask missing pixels and measure overlap in an equal-area projection. | A timing residual plot and a dated map. Without quality evidence, restrict the sonar output to a file inventory. |
| 36–65 | Test one forward-drift scenario if historical fields are available. Compare random sampling, contrast and shadow rules, and one vision model on a benchmark. | A withheld drift check and a blinded comparison on held-out sites. Log missing data. With only illustrations, omit performance claims. |
| 66–90 | Ask independent specialists to review anonymous candidates in randomized order. Capture decisions, time and disagreements. | A reproducible evaluation including misses, false alarms, unresolved cases, cost and reasons to continue or stop. |

### What counts as an improvement?

- Freeze the test sites, spatial matching tolerance and duplicate rules before scoring. Hold out every repeat pass of a test site. Remove filenames, coordinates, arrows and follow-up tracks from model inputs.
- Include ordinary terrain, rocks, acoustic artifacts and enough background imagery to test false alarms. Treat related observations such as [HH0009 and HH0009A][wreck] as one wreck event.
- Compare the first ten distinct candidates per method over the same area. Separately measure sites recovered in 60 minutes, confirmed false alarms per km² and unresolved cases. Keep unknown outcomes separate. Report raw counts and results by site.
- Expand only if an independent test recovers more known sites at equal effort, or recovers the same sites faster, without increasing confirmed false alarms. With very few sites, report individual cases and seek more evidence.

## From evidence to a search decision

A later study could compare search priorities under different assumptions about the final flight, debris drift and earlier coverage. For each area, estimate how likely debris was to be there before a search, how likely prior passes were to miss it, and what another pass could add per vessel-hour.

Track which inputs each map already uses. Reusing the same drift observation twice or assuming that repeated passes are independent can make a ranking look more certain than it is. If plausible assumptions reverse the ranking, identify the missing measurement first. Any operational recommendation would require independent domain review.

## Resources and research support

The first stage needs public documents, local analysis and a second reader. The pilot asks whether AI helps a specialist make better use of one hour. A language model could compare text, tables and maps, cite its sources and abstain when evidence conflicts. GIS and image processing would run separately. Original sonar would stay local by default.

The immediate needs are API credits for the pilot, access to survey metadata and independent review by flight dynamics, oceanography and sonar specialists. Track tokens, cost per verified record, storage, processing time and reviewer hours before seeking larger support. Publish methods and negative results so other maritime investigations can assess what transfers.

## Contribute

[Open an issue][issues] for a source correction, data-access method or proposed test. Include the source URL, page or product ID, survey date, observation, alternative explanation and a check someone else can repeat. For a method change, describe the comparison and expected failure cases. Keep the English and Chinese editions aligned.

Please respect the people aboard MH370 and their families. Keep personal information, speculative accusations and unverified coordinates out of public discussions. Share links where redistribution rights are unclear. Any credible lead should receive independent technical review and go to the responsible authorities before public claims.

[history]: https://www.atsb.gov.au/mh370-search-overview
[malaysia]: https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf
[debris]: https://www.mot.gov.my/en/Laporan%20MH%20370/Summary%20of%20Debris%20Recovered%20-%20Updated%2030%20Dec%202018.pdf
[operations]: https://www.atsb.gov.au/sites/default/files/investigation-reports/operational-search-for-mh370_final_3oct2017.pdf
[review]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf
[tables]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf#page=6
[coverage]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf#page=8
[update]: https://www.mot.gov.my/en/Kenyataan%20Media/Year%202026/MH370%20Search%20Operation%202025-2026%20-%20Update%20to%20Families.pdf
[restart]: https://www.bernama.com/en/news.php?id=2645100
[ashton]: https://www.cambridge.org/core/journals/journal-of-navigation/article/search-for-mh370/D2D1C4C99E7BFDE35841CFD70081114A
[bayes]: https://www.atsb.gov.au/sites/default/files/media/5733804/Bayesian_Methods_MH370_Search_3Dec2015.pdf
[flight]: https://www.atsb.gov.au/sites/default/files/media/5772107/ae2014054_final-first-principles-report.pdf
[drift]: https://www.atsb.gov.au/csiro-mh370-drift-reports
[release]: https://www.ga.gov.au/scientific-topics/marine-and-coastal/showcase/mh370-data-release
[overview]: https://researchdata.edu.au/the-search-flight-images-visualisation/3436437
[raw]: https://researchdata.edu.au/the-search-flight-processed-data/4062902
[portal]: https://www.ausseabed.gov.au/data
[faq]: https://ausseabed.gov.au/about/faqs
[benchmark]: https://arxiv.org/abs/2401.14546
[dataset]: https://umfieldrobotics.github.io/ai4shipwrecks/overview/
[community]: https://github.com/mkmyhre/mh370-analysis-tool/blob/main/docs/DATA-GUIDE.md
[wreck]: https://museum.wa.gov.au/maritime-archaeology-db/sites/default/files/no-322-mh370-shipwreck-analysis.pdf
[issues]: https://github.com/frinck/mh370-search-review/issues/new
[imagery]: https://www.atsb.gov.au/news/2022/mh370-satellite-imagery-analysis
[ashtonpdf]: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D2D1C4C99E7BFDE35841CFD70081114A/S037346331400068Xa.pdf/div-class-title-the-search-for-mh370-div.pdf
[era]: https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels?tab=overview
[ocean]: https://data.marine.copernicus.eu/product/GLOBAL_MULTIYEAR_PHY_001_030/description

## Quick Start

Requires **Python 3.11+** (Python standard library only; no external dependencies).

```bash
# Clone the repository
git clone https://github.com/frinck/mh370-search-review.git
cd mh370-search-review

# Run the unit and regression test suite
python3 -m unittest discover -v

# Run the reproducible BTO/BFO diagnostic pilot
python3 pilot.py
```

## License

Released under the [MIT License](LICENSE).
