# MH370 search plan for the first 14 days

**English** · [简体中文](SEARCH-PLAN.zh-CN.md) · [Project background](README.md) · [13 satellite records](satcom-review.csv)

**19 December 2026 · Public records review**

**If a sonar specialist had one more hour, which record should they open first? What evidence would let them set it aside?**

Start with the long, narrow area of lower detection probability in [Geoscience Australia’s Figure 3][gafig]. Check the original observation quality and any later passes. Independently assess whether plausible flight scenarios support further review of that area. We chose this case because the report maps part of it, classifies it and gives us a specific question to resolve. The evidence does not establish it as the most likely crash site.

This first pass covers published reports, a comparison of communication logs and an initial data register. Flight reconstruction, drift simulation, sonar image review and blind tests remain planned. We have no new location fix.

## The first three checks

| Order | Record to inspect | Most useful evidence to obtain | What would change our decision |
| --- | --- | --- | --- |
| 1 | The narrow area of about **21.7 km²** on [pages 8–9 of the GA review][ga]. It is part of the 48.91 km² class with lower detection probability. | Original boundary, minimum width, sonar look direction, quality flags and valid coverage from later underwater vehicle passes. Figure 3 shows only part of it. | If a good pass from a different angle resolved the limitation, document and deprioritize that portion. A support vessel track alone leaves coverage unknown. |
| 2 | The additional gaps totaling **1.57 km²** identified in the same review | For each polygon, compare original survey lines, adjacent swaths and exported no-data pixels. Test whether the shape could accommodate debris fields of different sizes. | Where source returns exist, check display and mosaicking errors. Where no signal was collected, AI cannot recover observations of the seabed. |
| 3 | Line `Z2L8N` and contacts `GA_01` and `GA_10` in [Table 2 on page 6][contacts] | Match vessel, sensor, line, time and file identifier in the [Phase 2 catalogue][catalogue]. Different sonar products can share a line name. | Both contacts were judged likely geological. Use them to test file matching only. If the match fails, pause image evaluation for these records. |

This is an order for **reviewing records**. GA examined about 4,900 km² around a specific proposed location and judged an aircraft debris field highly unlikely in the data examined. It lacked access to Ocean Infinity’s 2018 data for that review. These local figures cannot establish the current unsearched area or be extrapolated along the entire seventh arc.

## Connecting the seventh arc to seabed coverage

1. **Set a historical reference.** [Figure 14 on page 23 of the 2016 First Principles Review][fpr] describes the then-promising portion of the seventh arc between 32.5°S and 36°S and recommends about 25,000 km² of additional search. [Early CSIRO drift work][csiro] emphasized the vicinity of 35°S. Keep feasible tracks outside both ends of this interval. The 2016 synthesis already incorporates drift and earlier search results, so use it only as a comparison.
2. **Separate the campaigns.** Distinguish the Australian-led search, [Ocean Infinity in 2018][oi18], work before the March 2025 agreement, [the two phases through January 2026][mot] and [the December 2026 restart][dec]. Malaysia’s figure of 7,571 km² covers only the two post-agreement phases in its March update. Subtracting it from the contract area would give an unreliable estimate of what remains.
3. **Keep individual passes.** For each patch record provenance, survey date, coordinate system, sensor, valid footprint, navigation uncertainty, obstructions and rescan direction. Index with 1 km grid cells and keep original polygons for area and narrow-gap measurements. Distinguish unavailable evidence, documented gaps, limited detection and verified coverage quality. Repeated passes can share an acoustic shadow.
4. **Map only what the evidence supports.** If original swaths can be matched, start with a sample of up to 10 km² showing effective coverage, overlaps and uncertain edges. If all we have is a report illustration, deliver a file inventory and open questions. Defer area estimates.

## First satellite comparison

The [13 selected receptions](satcom-review.csv) come from [Malaysia’s communications log, pages 39–41][log]. We compared them with the [Australian release][au] and [Table 10.1 of the Bayesian study][dst]. Both logs describe the same transmissions. The three rows below are from 8 March 2014 UTC.

| Record | Message | Raw burst timing offset (BTO) | Raw burst frequency offset (BFO) |
| --- | --- | ---: | ---: |
| S11 · 00:10:59.928 | Routine handshake reply | 18,040 µs | 252 Hz |
| S12 · 00:19:29.416 | Terminal log-on request | 23,000 µs | 182 Hz |
| S13 · 00:19:37.443 | Log-on acknowledgement, last received aircraft burst | 49,660 µs | −2 Hz |

**Why can’t we estimate speed from the last two raw delays?** The messages used different channels and the second had anomalous log-on timing. The proposed comparison separates three uses of the data.

| Analysis | Rule to reproduce | Test |
| --- | --- | --- |
| A · [Ashton et al., section 3.3][ashton] | Correct S12 to 18,400 µs under this convention. Exclude S13 from ranging. | Calibrate against known positions in the paper. Check for a clock offset applied twice. |
| B · [Defence Science and Technology Group, section 5.2][cal] and [Table 10.1][dst] | After channel calibration and anomaly correction, fit both timings with standard deviations of 63 and 43 µs respectively, as tabulated. Exclude both final BFOs from the track fit. | Look for the opposite signs of the timing residuals reported in section 10.3. Then hold other inputs fixed and vary only the inclusion of S13 to measure the shift near the seventh arc. |
| C · [Australian Transport Safety Bureau descent analysis][bfo] | Examine 182 and −2 Hz separately in an end-of-flight model, varying oscillator warm-up, heading and descent rate. | Compare what rapid descent and extended gliding would each require. Retain multiple scenarios if the evidence cannot separate them. |

**Reading the CSV.** The `raw_` columns retain logged values. Blanks indicate unavailable observations. The two C-channel examples are individual bursts and cannot stand in for whole-call statistics. The `dst_t10_1_` columns map the study’s treatment to the corresponding UTC seconds. No corrections have been applied to the raw readings. `unlisted` means the table has no separate entry. Section 5.2 gives a general R600 standard deviation of 62 µs while the application table uses 63 µs. Retain both settings for sensitivity testing.

## First 14 days

Count from pilot launch. If modeling inputs are unavailable in week two, specify checks against the literature and known flight segments. Defer numerical tests to [phase two of the 90-day pilot](README.md#90-day-pilot).

| When | Task | Acceptance criteria |
| --- | --- | --- |
| Days 1–3 | Have a second reader independently check the 13 receptions and GA’s 20 detail rows. Use AI to extract fields and flag disagreements. | Trace every row to its page, keep derived values separate and log disagreements. Reserve examples with public answers for development. |
| Days 4–7 | Check satellite ephemerides, ground station coordinates, time conventions and known flight segments. Seek the boundaries and later survey records for the first two cases. | Fix calibration and held-out segments, error criteria and survey versions before fitting. State which decisions are blocked by missing inputs. |
| Days 8–11 | If inputs suffice, use a particle filter with the same radar starting distribution and winds across turn, airspeed, altitude, fuel and descent scenarios. Map the final transmission and possible impact areas separately. | Report timing and frequency errors on held-out observations, shifts along the arc and distances across it. Withhold area rankings if validation fails. |
| Days 12–14 | Compare each scenario against individual survey footprints. Seek independent review of the highest-priority record. | Deliver a one-page decision note explaining which images to review, which records to obtain and which cases to deprioritize. Leave the shortlist empty if warranted. |

**Choosing the first image.** For each patch with source imagery, consider the probability of debris settling there, the chance of a previous miss and the incremental chance of finding a target per reviewer hour under each scenario. If detection rates are poorly constrained, compare optimistic and conservative rankings. If a plausible change in calibration or coverage changes the first choice, seek the record that could distinguish those assumptions. Route patches without imagery to the data request list.

**Next test.** Use items 1, 10 and 19 of [Malaysia’s debris inventory][debris] for Réunion, Mauritius and Pemba Island in Tanzania. Simulate forward with historical currents, wind and waves, withholding one component at a time. Test arrival at the relevant coast by discovery, accounting for buoyancy and reporting delays. Three cases provide a consistency check only. Evaluate the [23 March 2014 optical imagery][optical] separately. Keep unidentified floating objects out of the baseline.

**When to expand.** On held-out sites, compare manual review, simple sonar rules and AI-assisted review over equivalent 60-minute sessions. Record known sites recovered, confirmed false alarms, unresolved cases and costs. Expand only if false alarms do not increase and reviewers find more sites or reach the same result faster. Refer potential contacts for independent sonar review and keep speculative coordinates out of public releases.

[gafig]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf#page=9
[ga]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf#page=8
[contacts]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf#page=6
[catalogue]: https://researchdata.edu.au/the-search-flight-processed-data/4062902
[fpr]: https://www.atsb.gov.au/sites/default/files/media/5772107/ae2014054_final-first-principles-report.pdf#page=23
[csiro]: https://www.atsb.gov.au/csiro-mh370-drift-reports
[oi18]: https://oceaninfinity.com/news/conclusion-of-current-search-for-malaysian-airlines-flight-mh370/
[mot]: https://www.mot.gov.my/en/Kenyataan%20Media/Year%202026/MH370%20Search%20Operation%202025-2026%20-%20Update%20to%20Families.pdf
[dec]: https://www.bernama.com/en/news.php?id=2645100
[log]: https://www.mot.gov.my/en/Laporan%20MH%20370/MH370%20Data%20Communication%20Logs.pdf#page=39
[au]: https://www.atsb.gov.au/sites/default/files/media/5772619/public_mh370-data-communication-logs.pdf#page=39
[dst]: https://www.atsb.gov.au/sites/default/files/media/5733804/Bayesian_Methods_MH370_Search_3Dec2015.pdf#page=99
[cal]: https://www.atsb.gov.au/sites/default/files/media/5733804/Bayesian_Methods_MH370_Search_3Dec2015.pdf#page=40
[ashton]: https://www.cambridge.org/core/journals/journal-of-navigation/article/search-for-mh370/D2D1C4C99E7BFDE35841CFD70081114A
[bfo]: https://www.atsb.gov.au/sites/default/files/media/5773389/ae-2014-054_mh370-search-and-debris-update_aug2017.pdf#page=6
[debris]: https://www.mot.gov.my/en/Laporan%20MH%20370/Summary%20of%20Debris%20Recovered%20-%20Updated%2030%20Dec%202018.pdf
[optical]: https://www.atsb.gov.au/news/2022/mh370-satellite-imagery-analysis
