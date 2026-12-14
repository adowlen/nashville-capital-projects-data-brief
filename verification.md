# Verification - Nashville Capital Projects brief, 2026-12-14

Python environment: system python3 (pandas, numpy, requests, matplotlib, Pillow verified importing together).

## Thesis (story gate 13.1, recorded before the full analysis, in reviewer-notes.md)
Nashville's capital program, as published in the Capital Project Management System, shows revised budgets, funding and spending concentrated in a small number of departments and statuses, with measurable drift between initial and revised budgets and a share of projects whose spending is well below their revised budgets.

## Pre-flight audit
Script: code/audit.py. Output: data/audit_output.txt. Result: AUDIT PASS, run before build_stats, charts, and prose.

- Zero/null sentinel handling: budget fields counted per field (InitialBudget null 6 / zero 300 / positive 1,150; RevisedBudget null 428 / zero 693 / positive 335; TotalSpentToDate null 222 / zero 953 / positive 281; CurrentAmountFunded null 428 / zero 849 / positive 179; TotalFundsCommitted null 428 / zero 852 / positive 176). Null and zero are treated as no budget recorded and excluded from every rate denominator. ProjectPctComplete carries one out-of-range sentinel-style value, 1,000,000 (Various Schools, Metro Nashville Public Schools, Countywide layer), excluded from percent-complete statistics; 424 valid 0-100 rows remain of 425 non-null.
- Matched-vs-excluded sample (polarity check): the drift filter (both budgets > 0) matches 271 rows and excludes 1,185; the audit prints a 3-row matched sample and a 5-row excluded sample, and a worked polarity line (revised minus initial for the first matched row). Direction confirmed: drift is revised minus initial.
- Numerator/denominator unit agreement: every rate is dollars over dollars or rows over rows on a stated matched basis. The audit records the central trap explicitly: overall spent ($1,304,983,591.70, all rows) over overall revised ($346,891,449.22, all rows) is NOT a valid rate, because the fields cover different row sets; spent-versus-revised is computed only on the 335 rows with RevisedBudget > 0 ($75,391,119.75 / $346,891,449.22 = 21.73 percent).
- Categorical exhaustiveness: the audit records the full Counter of _layer_name (4 values), Department (20), ProjectStatus (6), ProjectPhase (16 including null), ProjectCategory (19 including null), ProjectType, AssetType, ProjectClass, ProjectServiceType, and ProjectSubCategory in data/audit_output.txt. No hardcoded categorical filter is used; rankings are the top recorded strings by rows, and every printed group carries its row count.
- Duplicate check: no project ID field exists. Name-plus-department pairs: 1,361 unique in 1,456 rows; 54 pairs appear more than once covering 149 rows; 0 exact duplicate rows excluding OBJECTID, GlobalID, and layer. Handling: all rows kept as the published unit, pair counts reported.
- CouncilDistricts: blank/null on 98 rows; multi-value comma strings on 137 rows; zero-padding inconsistent. Exploded in the audit and in build_stats: 1,667 mentions, 35 distinct districts after integer normalisation; mentions are never added back to row totals.
- Coverage by layer (audit): RevisedBudget is null on 61 of 64 Countywide rows and 304 of 636 Points rows, and only four departments (NDOT, Metro Parks, General Services, East Bank Development Authority) have any row in the drift basis. This is printed prominently in the brief.

## Join hygiene (Section 10.2)
- No external join is performed; all groupings are internal to the four layers of the single service, stacked with a layer tag. No spatial or relational join, so street-snapping and match-rate items are not applicable. The four layers share one field schema (layer 4 publishes no GlobalID); stacking is a union, not a join, and layer counts are the internal control for it.
- Physical scale: 1,456 project rows, 20 departments, 6 statuses, 35 council districts (1,667 mentions), printed alongside the shares in the brief.
- Built-in internal control group: status counts, department counts, and layer counts each reproduce the full 1,456 row count exactly (audit control lines). The independent verifier's csv-only recomputation also reproduces stats.json (data/verify_independent_output.json).

## Methods checklist (Section 3)
- Base rates and exposure: shares are over the full recorded population of each stated group (all 1,456 rows, or the stated matched budget basis). No external exposure denominator (capital plan total, population, lane-miles) exists in the service, and the brief implies no per-capita or per-mile pattern; the all-row budget sums are explicitly not divided by each other because their row coverage differs.
- Direction of causality: no causal claim is made; the "What this might mean" section carries the strongest alternatives (revised-budget coverage subset; project timing/schedule) alongside the reading.
- Category and definition changes over the window: the service is a snapshot with no edition history, so no time-window comparison is made. Recording patterns are findings: 428 rows with no ProjectCategory, ProjectPhase, RevisedBudget, CurrentAmountFunded, or TotalFundsCommitted (concentrated in the Points and Countywide layers), one ProjectPctComplete value of 1,000,000, and inconsistent CouncilDistricts zero-padding.
- Exact date range: snapshot pulled 2026-12-14, stated in the brief, stats.json, and Methods. Recorded project date ranges are reported per field; some recorded dates fall after the snapshot and are reported as recorded. The December 13 count (1,461) is the leads-log verified count; the 5-row change is labeled derived.
- Joins: none (layer union only). Match-rate item not applicable; the internal controls above are recorded instead.
- Small counts: every ranked group is printed with its row count; groups under about 30 rows are flagged where they appear (Cancelled 7 rows; East Bank 11 and General Services 15 rows in the matched bases; six departments with 2 rows or fewer). Percentages are never printed on a group without its count or basis.
- Official definitions: field labels are the service's own; department and status strings are reported as recorded.

## Independent verification
Script: code/verify_independent.py (separate csv-only implementation, standard library). Output: data/verify_independent_output.json. PASS: all 12 checks pass - rows 1,456; by-layer counts; status counts; initial, revised, and spent all-row sums; drift basis 271 rows and drift 7.04 percent; spent-versus-revised matched basis 21.73 percent; unique name-plus-department pairs 1,361; district mentions 1,667 across 35 districts; valid percent-complete rows 424.

## Sync gate (Section 10.3)
- README dependency list matches code imports (requests for pull; pandas/numpy for audit and build; matplotlib for charts; standard library only for the verifier; Pillow for the hero composite).
- Every number in brief-draft.md cross-checked against stats.json after the final build_stats run, including derived figures (271-row drift $20,660,411.76 and 7.04 percent; 335-row spent share 21.73 percent; 862 / 1,456 = 59.20 percent; 1,269 / 1,456 = 87.16 percent; 452 / 1,456 = 31.04 percent and 1 in 3.22; 142 / 1,667 = 8.52 percent of mentions; 1,456 - 1,461 = -5 rows). One cross-check error found and fixed during QA: the remaining-16-departments row count was corrected to 114.

## Story gate (Section 13)
- Thesis: above, recorded before the full analysis. Findings serve it in substance (concentration: top 3 departments 87.16 percent of rows, NDOT alone 59.20 percent; drift 7.04 percent on the matched basis; spending 21.73 percent of revised on the matched basis), with one recorded qualification: the revised-budget evidence covers only four departments, so the concentration finding is partly a coverage finding. Noted in reviewer-notes.md.
- Cold reader: COMPLETED 2026-12-14, two passes. Pass 1: point matched the thesis in substance (coverage subset, drift, spending), but the most memorable number was the out-of-range ProjectPctComplete value, a story defect. Structure fix applied the same run, figures untouched: the body and Who-can-act sections no longer name that value (detail stays in Methods and this file). Pass 2 (fresh reader, finished brief only): point - "Nashville's published capital-projects data cannot support a program-wide budget story because revised budgets exist for only 335 of 1,456 projects and just four departments, so the only honest figures are matched-basis ones - a 7.04% budget drift and 21.73% spent against revised budgets on that small subset." Most memorable number: Metro Water Services' $1,554,927,218.89 initial budgets with zero revised-budget rows - the coverage-gap headline. Bored/lost: the status-through-dates catalog stretch reads as an inventory; those sections carry the audit burden, no figure changed. Story gate PASS after the structure fix.
- Human-scale conversion: headline section carries derived conversions - about 1 project in 3.22 recorded Complete, and about 22 cents of each revised budget dollar recorded as spent to date on the matched basis (stats.json human_scale_derived).

## Hero check
PASS (2026-12-14): hero art generated (hero_source/ webp - Nashville skyline construction scene with a mostly blank budget ledger in the foreground, dark charcoal / amber / teal, narrative scene carrying the coverage-gap argument), headline composited with code/hero_composite.py over a dark scrim, hero.png viewed: headline and source line fully legible on a clean dark field.

## Chart check
All three charts viewed after rendering (status counts, department counts top 8, spent as percent of revised by department on the matched basis): no clipping, values labeled, each chart prints its basis on the axis. The spent-percent chart contains only the four departments that have a revised-budget basis, and its axis states the basis (rows with RevisedBudget > 0 only); no figures from different scopes are juxtaposed without labels.

## Privacy check
The brief names no individual: figures are aggregates by status, department, category, phase, and council district. Project names appear only in the audit's matched/excluded samples and the percent-complete outlier note, as published system strings.
