# MH370 Search Review

**English** · [简体中文](README.zh-CN.md)

An independent project to review historical sonar coverage in the search for Malaysia Airlines Flight MH370 and test whether AI can help specialists decide what to examine first.

**Status · Research plan, 19 December 2026.** No sonar analysis has been run here. This project has no official affiliation and makes no claim about the aircraft’s location.

## What would you review in one hour?

A sonar image can show an unusual object. A coverage map can show where the sensor had a poor view. Neither tells us, on its own, where the aircraft came to rest. Our first goal is to give a reviewer three things they can check independently.

| Planned output | Question it should answer |
| --- | --- |
| Dated coverage map | Where is usable imagery available, and what limits its interpretation? |
| Ranked observations | Which features merit another look, and what else could explain them? |
| Blinded evaluation | At the same review budget, does AI recover more known targets than simple rules? |

## Start with a published review

[Geoscience Australia’s 2022 review, pp. 8–10][review] examined a request covering a 40-nautical-mile radius around a proposed site. We chose this case because the report provides a map, an area breakdown and an independent assessment. The proposed site is a test case only.

| Published observation | What it means for this project |
| --- | --- |
| About 4,900 km² of the roughly 17,000 km² requested area had high-resolution Phase 2 data available to that review. | The remainder included areas surveyed by Ocean Infinity or mapped at lower resolution. A missing public layer cannot establish that an area went unsearched. |
| The report counted 72.79 km² of gaps and areas with a lower probability of detection. | The original search recorded 71.22 km². The review identified another 1.57 km². Check later surveys before treating either figure as a current gap. |
| Reviewers flagged 11 additional features. | An independent specialist considered all 11 unlikely to belong to an aircraft debris field. Finding more anomalies alone tells us little about performance. |

The review concluded that an aircraft debris field was highly unlikely **within the Phase 2 data examined**. Preserve that boundary when citing the result. Record [the search that resumed in December 2026][resumption] separately. A search announcement alone cannot establish which seabed a sensor imaged.

## Pilot 1 · Reproduce one section of the coverage map

1. **Select a survey line.** Use the [Australian data release][release] and [marine portal][portal] to locate high-resolution imagery within Figure 3 of the review. Record acquisition date, usage rights, coordinate system, pixel size and missing-data values. If only an overview is available, document its limits and stop short of precise area estimates.
2. **Keep two fields per cell.** Record access as downloadable, report only or unknown. Separately classify imaging quality as usable, low visibility, documented gap or undetermined. Use coarse bathymetry for terrain context. Preserve overlapping passes and calculate their union in an equal-area projection.
3. **Compare like with like.** Match extent and survey vintage before comparing with Figure 3 and Table 3. Explain differences from projection, rasterization, layer resolution or later passes. List any part that cannot be reproduced.
4. **Trace each finding.** Attach the area ID, survey date, source URL, page or line ID, resolution, supporting observations, alternative explanations, later surveys and open questions.

**First milestone:** publish one reproducible map excerpt with a discrepancy log. If the source layers are insufficient, publish the precise missing inputs and their effect on the result.

## Pilot 2 · Test anomaly ranking without revealing the answers

The [ATSB’s 2017 operational report][operations] describes 661 areas of interest, 82 targets investigated further and ruled out as related to MH370, and four shipwrecks. These counts do not guarantee that labeled, unannotated imagery is publicly available.

- **Verify one example.** Trace IOS-002 from [Western Australian Museum, Figure 33][wreck] to its original survey line. Treat HH0009 and HH0009A as one wreck event. If only an annotated illustration is available, use it as a case study and exclude it from scoring.
- **Prevent leakage.** Hold out entire sites, including repeat passes. Keep coordinates and labels with the evaluator. Remove names, annotations and follow-up track clues from model inputs. Include rocks, imaging artifacts and comparable terrain.
- **Compare three approaches.** Rank the same area by random sampling, local brightness and acoustic-shadow rules, and a vision model. Define spatial matching and duplicate handling before scoring. Review the top ten distinct candidates per method.
- **Report what happened.** Show each known target’s rank, misses, confirmed false alarms, unresolved observations and review time. Leave unlabeled features unresolved. Report small samples case by case.
- **Decide whether to scale.** Expand only if the model finds more known targets for the same effort or achieves the same result faster on held-out areas. Otherwise retain the simpler method and publish the failure cases.

A shipwreck tests whether a method can surface unusual features. Aircraft debris may be scattered across a much larger area. The AF447 example in [Appendix A][review] helps compare shapes and scale, but one image cannot establish aircraft detection sensitivity.

## From historical coverage to future search priorities

A later study would reproduce the [satellite and flight-performance analysis][flight] and compare it with [CSIRO debris-drift research][drift]. Track shared inputs to avoid counting drift evidence twice when a published map already incorporates it.

For each area, separate the estimated probability of impact, the chance of missing debris in prior surveys, expected detection on a new pass and vessel time. Vary uncertain assumptions. If the ranking reverses, report which additional measurement would resolve the uncertainty before recommending a location.

## Measure the value of language models

Process sonar and geospatial data locally. In a separate trial, manually verify 20 records covering survey boundaries, dates, sensors and limitations. Compare manual and model-assisted extraction on time, citation accuracy, omissions and actual input and output tokens. Estimate fixed setup costs and per-record costs separately before requesting API support.

## Contribute evidence

[Open an issue][issues] with a source link, page or survey line, acquisition date, what you observed, an alternative explanation and a check someone else can repeat. Document redistribution rights before sharing imagery. Treat unverified observations as leads and avoid presenting them as a crash location.

[review]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf
[resumption]: https://www.bernama.com/en/news.php?id=2645100
[release]: https://www.ga.gov.au/scientific-topics/marine-and-coastal/showcase/mh370-data-release
[portal]: https://portal.ga.gov.au/persona/marine
[operations]: https://www.atsb.gov.au/sites/default/files/investigation-reports/operational-search-for-mh370_final_3oct2017.pdf
[wreck]: https://museum.wa.gov.au/maritime-archaeology-db/sites/default/files/no-322-mh370-shipwreck-analysis.pdf
[flight]: https://www.atsb.gov.au/sites/default/files/media/5772107/ae2014054_final-first-principles-report.pdf
[drift]: https://www.atsb.gov.au/csiro-mh370-drift-reports
[issues]: https://github.com/frinck/mh370-search-review/issues/new
