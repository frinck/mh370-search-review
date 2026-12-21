# MH370 pilot results

**English** · [简体中文](PILOT.zh-CN.md) · [Overview](README.md) · [Checks](CHECKS.md) · [Numerical results](pilot-results.json)

**21 December 2026 · Defer geographic ranking.** We reproduced the ground calibration. The model still struggles to predict the signal during climb. Even after a separate check against one unanswered phone call, 343 combinations of starting latitude and speed remained consistent with the screening criteria.

AI assisted with source extraction and programming. The calculations ran locally in Python without a paid API. No independent human blind review has taken place. The experiment has not identified wreckage or a new crash location.

## How much does a phone call add?

Use burst timing offsets (BTO) to infer aircraft-to-satellite distance. Compare predicted burst frequency offsets (BFO) with observations along each constructed track. Times are UTC on 7–8 March 2014.

| Step | Combinations retained | Criterion |
| --- | ---: | --- |
| Construct paths | 1,066 | Start at 41 latitudes along the 19:41 arc, each at 26 constant ground speeds. Solve for the southerly crossing of each subsequent timing arc. |
| Screen routine replies | 489 | Absolute frequency error at most 7 Hz at each of 19:41, 20:41, 21:41, 22:41 and 00:11. |
| Check the 23:14 call | 343 | Reserve the call from path construction and initial screening. At its 29 receive times, compute the signed frequency errors. Require the absolute value of their mean to be at most 7 Hz. |

**The call excluded 146 of the initial matches.** Changing the first screen to 5 or 9 Hz leaves 140 or 865 combinations, respectively, before the call. Grid counts have no probability weights. The same communications system produced both measurements, so biases can be shared.

Following [Ashton et al., section 6.2 and Table 9][paper], start from 4°S through 6°N in 0.25° steps at 375–500 knots in 5-knot steps. We assume 10 km altitude, advance on a sphere of radius 6,371 km and measure signal distances on WGS84. The timing matches are built into the geometry. Average inbound and outbound bearings circularly except at the first point where we use the outbound bearing. Use rounded satellite and ground receiver frequency corrections from Table 9, fixed at −33 Hz over the call. These are simplified assumptions, with no calibration of posterior probability.

## The last eight seconds

[Log page 41][log41] shows the 00:19:29.416 request and 00:19:37.443 acknowledgement, 8.027 seconds apart. The following diagnostics use all 489 initial matches.

- Level continuation predicts a BFO **67.2–81.6 Hz above** the first observation of 182 Hz. The model fails here. The [ATSB analysis][descent] also considers oscillator warm-up, heading and descent. These residuals cannot isolate a descent mode.
- Subtract 4,600 µs once from the first BTO, obtaining 18,400 µs. Continue from this point at constant speed and course. For the second BTO, choose the nearest integer multiple of the [empirical anomaly period][timing] to the model discrepancy. Four periods give 18,380 µs and a median observed-minus-predicted residual of **−25.74 µs**. Substituting the hardware clock period of 7,812.5 µs changes the median to **+4.26 µs**. This is a sensitivity check only. The multiplier is model-dependent and the measurements are quantized in 20 µs steps. The sign cannot resolve direction of travel.

## Known flight checks

From 17 ground records in [Tables 2–3][paper], the mean bias is −495,679.29 µs and the peak round-trip error is 17.69 km. Separately, fitting the first 11 samples using interpolated satellite geometry gives a **4.68 km single-leg slant range RMSE** on the last six stationary samples. This measures satellite range error at the gate, not horizontal location precision.

| Reception | Initial range error | Level BFO error | ACARS range error | ACARS BFO error with mean climb |
| --- | ---: | ---: | ---: | ---: |
| 16:42:31.906 | +5.25 km | −20.21 Hz | +6.58 km | +23.57 Hz |
| 16:55:53.407 | −4.99 km | −33.44 Hz | −3.21 km | −3.21 Hz |
| 17:07:19.407 | −11.24 km | −1.13 Hz | −6.68 km | −0.92 Hz |

Range error is geometric minus inferred range. BFO error is predicted minus observed. Initial checks use published early positions and assumed heights. The two right columns use linear interpolation of coordinates and altitudes from five-minute [ACARS samples][acars], segment velocities and pressure altitude as a proxy for geometric height. The final sample requires 36.407 seconds of extrapolation. The initial failures remain on record. Using mean climb still fails at the first point. This second comparison was added after observing the errors.

**Source discrepancy.** At 17:06:43 the [message image][acars] shows 102.813°E, while [Table 1.9A][summary] and [Table 2.4A][summary2] give 102.713°E. The preceding sample has the same longitude shift. Propagating both pairs gives roughly 11.1 km separation and range errors of −6.68 and −14.43 km. An [earlier community transcription][errata] also notes corrections. This early-flight discrepancy does not imply an 11.1 km shift of the seventh arc.

## Data provenance

| File | Inputs and treatment |
| --- | --- |
| [receptions.csv](receptions.csv) | [Malaysian log][log], PDF pages 22, 28, 33 and 39–47. Three early checks, 11 later R-channel messages and 80 C-channel receptions. The 91 later rows were compared with the [ATSB copy][au] of the same observations. Channel suffix excludes the IOR prefix. Three page numbers concatenated with frequencies during text extraction were separated against the page images. Keep both channel records at 18:39:57.360. |
| [satcom-review.csv](satcom-review.csv) | All 13 selected observations match. The call means are 87.82 and 217.28 Hz. The columns keyed to [Table 10.1][dst] describe a separate study's choices. We have not reproduced the full DST filter. |
| [ground-geometry.csv](ground-geometry.csv), [calibration.csv](calibration.csv), [satellite.csv](satellite.csv) | [Ashton et al.][paper], Tables 2, 3 and 4. Use linear ground interpolation and cubic Hermite interpolation of the flight ephemeris. Early checks use the 11-sample fit. The later grid uses the published bias. Tables 7–9 supply reference positions, speed, track and frequency terms. |
| [acars.csv](acars.csv) | Malaysia's [message image][acars] alongside [Table 1.9A][summary]. The table columns preserve apparent typographical errors verbatim. Only the last two table longitudes enter the alternative calculation. |
| [ga-review.csv](ga-review.csv) | [Geoscience Australia, Tables 1–3][ga]. Map 20 detail rows covering 81,315 files, 11 contacts and 8 line names. Historical gaps total 23.88 km². Limited detection accounts for 48.91 km² including the roughly 21.7 km² strip. No subsequent coverage determination or source sonar analysis. |

**Next decision.** Seek finer early track and vertical speed observations. Check the original sensor files, look directions and valid swaths for `Z2L8N` via [AusSeabed][portal]. Unknown survey quality remains unknown. Particle filtering, wind, fuel, debris drift and blind image evaluation remain open.

## Reproduction

Python 3.10+ with the standard library. From the repository root, test against the committed numerical output before regenerating it.

```sh
python3 -m unittest -v
python3 pilot.py
```

[paper]: https://doi.org/10.1017/S037346331400068X
[log]: https://www.mot.gov.my/en/Laporan%20MH%20370/MH370%20Data%20Communication%20Logs.pdf
[log41]: https://www.mot.gov.my/en/Laporan%20MH%20370/MH370%20Data%20Communication%20Logs.pdf#page=41
[au]: https://www.atsb.gov.au/sites/default/files/media/5772619/public_mh370-data-communication-logs.pdf
[dst]: https://www.atsb.gov.au/sites/default/files/media/5733804/Bayesian_Methods_MH370_Search_3Dec2015.pdf#page=99
[timing]: https://www.atsb.gov.au/sites/default/files/media/5747317/ae2014054_mh370-definition_of_underwater_search_areas_3dec2015_update.pdf#page=24
[descent]: https://www.atsb.gov.au/sites/default/files/media/5773389/ae-2014-054_mh370-search-and-debris-update_aug2017.pdf#page=6
[acars]: https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf#page=160
[summary]: https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf#page=159
[summary2]: https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf#page=423
[errata]: https://www.mh370wiki.net/Communications%3A9M-MRO_Position_Report
[ga]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf#page=6
[portal]: https://www.ausseabed.gov.au/data
