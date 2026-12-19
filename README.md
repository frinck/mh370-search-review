# MH370 Search Review

**English** · [简体中文](README.zh-CN.md)

**Can AI help a sonar specialist make better use of one hour?** We plan to test whether software can identify which historical observations deserve a second look in the search for Malaysia Airlines flight MH370.

**19 December 2026 · Independent feasibility study.** We have checked published tables. We have not analyzed original sonar imagery, found wreckage or established a new search area. The project has no official affiliation.

## What is feasible?

| Decision | Work | Evidence needed to proceed |
| --- | --- | --- |
| **Start now** | Reconcile survey reports, trace each claim to a page and flag contradictions. | A second reader can reproduce the finding. |
| **Conditional** | Rebuild coverage for one small area. Distinguish missing imagery from imagery that is hard to interpret. | Original georeferenced files, quality information and repeat-pass history. |
| **Conditional** | Compare AI with simple rules for ranking unusual features. | Hidden test sites, representative background and independent reviewers. |
| **Defer** | Recommend where a vessel should search next. | Validated flight and drift models, survey boundaries, plausible detection rates and vessel costs. |

**The immediate constraint is access to the right observations.** A vision model can help review recorded signals. It cannot recover a seabed observation that was never made. More language-model tokens cannot resolve that distinction.

## First result · What does 72.79 km² mean?

[Geoscience Australia’s 2022 review][review] examined about 4,900 km² of high-resolution Phase 2 data within a requested area of roughly 17,000 km². It found an aircraft debris field highly unlikely in the data examined. The figures below describe that historical review only.

| Table 3, grouped by what the sensor recorded | Area | What to check next |
| --- | ---: | --- |
| Data present, lower probability of detection | 48.91 km² | Check viewing direction, terrain and other passes. |
| Remaining entries classified as gaps | 23.88 km² | Check original masks and later infill surveys. |
| **Combined** | **72.79 km²** | Neither the total nor the gap subtotal establishes how much remains unsearched today. |

The same total splits by reporting date into 71.22 km² previously documented and 1.57 km² added in 2022. Adding the two breakdowns together would count the same area twice. The [original search report][operations] explains why valid imagery can have lower detection confidence.

**One unresolved discrepancy matters for AI.** On page 6, the methods text describes 10 cm side-scan sonar data. Table 1 lists 1 m for the Fugro Equator side-scan product. A 10 m feature spans 100 pixels at one spacing and 10 at the other. Inspect the original product before choosing a model scale. These may be different processing levels.

## The plan

1. **Check the evidence.** Compare manual and AI-assisted review on 20 records. Measure citation accuracy, missed discrepancies, review time and cost. Trace one survey line, `Z2L8N`, to its original files. [Table 2][tables] lists two observations on that line, which makes it useful for checking the records. We draw no location inference from it.
2. **Run a blind test.** If we can obtain original imagery and independent labels, hide known wreck locations. Compare random sampling, simple sonar rules and a local vision model. With ten candidates per method, count known sites recovered, false alarms, unresolved cases and review time. Shipwrecks test anomaly ranking only.
3. **Decide whether to expand.** Publish results and misses. Scale up only if experts recover more known targets for the same effort or reach the same result faster on new sites. If source files are missing, publish a data inventory and pause image analysis. Future search recommendations also require [flight modeling][flight], [drift evidence][drift] and updated survey coverage.

The [5 m overview][overview] contains overlapping layers. Its publisher recommends [higher-resolution products][raw] for detailed analysis. We have located both catalog records. **Retrieval of the target line remains unverified.** Later searches, including [the December 2026 restart][restart], need their own dated survey records.

## How to help

The most useful contribution today is a reproducible path to an original survey line, its quality mask or its later resurvey history. [Open an issue][issues] with the source, product ID, date, license, what you checked and what remains uncertain. Please share links when redistribution rights are unclear.

A candidate is a request for expert review. Treat it with care for the 239 people aboard and their families. Keep unverified coordinates, personal information and accusations out of public issues.

[review]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf
[tables]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf#page=6
[operations]: https://www.atsb.gov.au/sites/default/files/investigation-reports/operational-search-for-mh370_final_3oct2017.pdf
[overview]: https://researchdata.edu.au/the-search-flight-images-visualisation/3436437
[raw]: https://researchdata.edu.au/the-search-flight-processed-data/4062902
[restart]: https://www.bernama.com/en/news.php?id=2645100
[issues]: https://github.com/frinck/mh370-search-review/issues/new
[flight]: https://www.atsb.gov.au/sites/default/files/media/5772107/ae2014054_final-first-principles-report.pdf
[drift]: https://www.atsb.gov.au/csiro-mh370-drift-reports
