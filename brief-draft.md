# Nashville capital projects: 1,456 published projects, revised budgets on 335

**One-line summary:** Metro Nashville's Capital Project Management System publishes 1,456 project rows across four geometry layers, and on the 271 rows that carry both an initial and a revised budget above zero, revised budgets total $313,965,775.22 against $293,305,363.46 initial - a drift of $20,660,411.76, or 7.04 percent (derived) - while on the 335 rows with a revised budget above zero, spending to date is $75,391,119.75, or 21.73 percent of revised budgets (derived).

Machine Readable pulled all four layers of the Capital Project Management System service on December 14, 2026; the pulled row count matches the server's own count for every layer (Lines 657, Points 636, Polygons 99, Countywide 64; 1,456 in total). The count verified when this topic was chosen on December 13, 2026 was 1,461, so the published total is 5 rows lower at this pull (derived from the two counts, all 5 in the Lines layer). One row is one project record as published in one geometry layer. The service carries no project ID field: project name plus department gives 1,361 unique pairs across 1,456 rows, 54 pairs appear more than once covering 149 rows, and there are 0 exact duplicate rows once record IDs and layer are set aside. All rows are kept as the published unit in this brief, and pair counts are reported alongside row counts.

## The budget fields do not cover the same projects

This is the condition every dollar figure in this brief sits under. InitialBudget is above zero on 1,150 rows, null on 6, and zero on 300. RevisedBudget is above zero on only 335 rows, null on 428, and zero on 693. TotalSpentToDate is above zero on 281 rows, null on 222, and zero on 953. CurrentAmountFunded is above zero on 179 rows (sum $78,204,602.00 across all rows) and TotalFundsCommitted on 176 rows (sum $63,709,996.61 across all rows).

Summed over all rows, initial budgets total $3,626,847,726.59, revised budgets $346,891,449.22, and spending to date $1,304,983,591.70. Those three sums describe different sets of projects, so this brief does not divide one by another. Every rate below is computed on a stated matched basis: the same rows on both sides of the division.

Coverage also differs by department. Only four departments have any rows at all in the revised-budget basis: the Nashville Department of Transportation, Metro Parks, General Services, and the East Bank Development Authority. Metro Water Services records $1,554,927,218.89 in initial budgets and $832,487,751.64 in spending across its 73 rows, and Metro Nashville Public Schools records $553,094,810.00 in initial budgets across its 192 rows, and neither department has a single row with a revised budget above zero in this service. The drift and spent-versus-revised figures below therefore describe the departments that publish revised budgets, not the whole published program.

## Budget drift, on the matched basis

On the 271 rows with both budgets above zero (185 rows unchanged, 55 revised up, 31 revised down; median drift $0.00):

- Initial budgets on those rows: $293,305,363.46. Revised budgets: $313,965,775.22. Drift: $20,660,411.76, or 7.04 percent (derived).
- By department on the same basis: Metro Parks, 138 rows, drift 2.76 percent (derived); Nashville Department of Transportation, 107 rows, drift 0.45 percent (derived); General Services, 15 rows, drift 1.88 percent (derived); East Bank Development Authority, 11 rows, included in the 271-row total above. The General Services and East Bank groups are under 30 rows and are flagged as small groups.

## Spending against revised budgets, on the matched basis

On the 335 rows with a revised budget above zero, revised budgets total $346,891,449.22 and spending to date totals $75,391,119.75, which is 21.73 percent (derived). On 12 of those 335 rows, spending to date is above the revised budget. By department on the same basis: East Bank Development Authority 79.39 percent (derived, 11 rows, small group), Metro Parks 27.65 percent (derived), Nashville Department of Transportation 13.52 percent (derived), and General Services 9.23 percent (derived, 15 rows, small group).

The published ProjectPctComplete field is sparser: it is recorded on 425 rows, one of them outside the 0 to 100 range of a percent and excluded here (detail in Methods). On the remaining 424 rows, the median recorded value is 21.5 and the mean is 38.88 (derived); 72 rows record 100 and 153 rows record 0. Because spending is recorded on a different row set, this brief uses spent-versus-revised on the matched basis above as its progress measure and reports the percent-complete field as recorded.

## Status and department concentration

By ProjectStatus (basis: all 1,456 rows): In Progress 528 rows (36.26 percent, derived), Complete 452 rows (31.04 percent, derived), Planned 351 rows (24.11 percent, derived), On Hold 76 rows (5.22 percent, derived), Scheduled 42 rows (2.88 percent, derived), and Cancelled 7 rows (0.48 percent, derived, small count). By phase, 428 rows record no ProjectPhase; among the rest, Complete is 348 rows, Plan Design 262, and Planning/Scoping 107. By category, 428 rows record no ProjectCategory; the largest recorded categories are Paving 323 rows, Sidewalk 129, Traffic 110, and Bridge 84.

By department (basis: all 1,456 rows, 20 departments): Nashville Department of Transportation 862 rows (59.20 percent, derived), Metro Parks 215 rows (14.77 percent, derived), Metro Nashville Public Schools 192 rows (13.19 percent, derived), and Metro Water Services 73 rows (5.01 percent, derived). The top three departments together hold 1,269 rows, or 87.16 percent (derived). The remaining 16 departments hold 114 rows combined, and six of them hold 2 rows or fewer.

Human scale (derived): about 1 project in 3.22 in the published system is recorded Complete, and on the matched revised-budget basis about 22 cents of each revised budget dollar is recorded as spent to date.

## Council districts

CouncilDistricts is a comma-separated string, recorded with inconsistent zero-padding ("06" and "6" both appear). This brief splits multi-value strings and normalises each token to an integer district number. On that basis: 1,358 rows list at least one district, 98 rows list none, 137 rows list more than one district, and the total is 1,667 district mentions across 35 distinct districts. These are mentions, not rows: a multi-district project counts once per district listed, so mention counts are never added back to row totals. The largest mention counts are District 19 with 142 mentions (8.52 percent of mentions, derived), District 2 with 103 (6.18 percent, derived), District 21 with 100 (6.00 percent, derived), District 6 with 89, and District 17 with 72.

## Dates

Date fields are stored as epoch milliseconds in the service and are reported here as calendar dates. Estimated start dates are recorded on 1,280 rows and run from 2005-06-15 to 2031-06-30; estimated finish dates on 1,202 rows, from 2016-12-31 to 2035-01-20; actual start dates on 634 rows, from 2019-01-01 to 2026-12-20; and actual finish dates on 391 rows, from 2024-12-17 to 2026-12-30. Some recorded dates fall after the December 14, 2026 snapshot; they are reported as recorded.

## What this might mean

One reading is that, among the projects where Metro publishes both budgets, revisions are modest in aggregate (7.04 percent, derived) and concentrated in a minority of projects (86 of 271 rows changed at all), while spending recorded against revised budgets is at an early stage (21.73 percent, derived) - a pattern consistent with a published program in which most matched-basis projects are still in progress, as the status counts also show (528 In Progress against 452 Complete).

The strongest alternative explanation is coverage. Revised budgets, funding, and committed amounts are published for only a subset of projects and only four departments, and the two departments with the largest initial-budget totals publish no revised budgets at all in this service. On that reading, the drift and spending rates describe the record-keeping of the publishing subset rather than the delivery of the full capital program, and any program-wide statement would need the revised-budget fields populated for the remaining departments. A second alternative is timing: a project recorded early in its life will show low spending against its revised budget as a matter of schedule, and this service's date fields are too unevenly recorded to separate schedule from pace. The dataset alone cannot separate these readings, and this brief does not.

## Who can act

- **Metro Department of Finance / Capital Projects**, which administers the capital program and this system: the lever is populating RevisedBudget, CurrentAmountFunded, and TotalFundsCommitted for every published project, including Metro Water Services and Metro Nashville Public Schools, so program-wide drift and spending rates can be computed on one basis. Cost class: low-cost operational change. Outcome measure: the field coverage counts in this service on a later pull, checked against the coverage recorded here (335 of 1,456 rows with a revised budget above zero).
- **Metro Council Budget and Finance Committee**, which oversees capital spending: the lever is asking departments to report drift and spending on a matched basis (same projects on both sides) in capital reporting, so all-row sums covering different project sets are not divided by each other. Cost class: low-cost operational change. Outcome measure: the committee record of the request and the basis stated in the next capital report, checked against this service on a later pull.
- **Department heads for the publishing departments (NDOT, Metro Parks, General Services, East Bank Development Authority)**: the lever is correcting out-of-range values in the published fields, starting with the out-of-range ProjectPctComplete value recorded in Methods. Cost class: low-cost operational change. Outcome measure: the range of ProjectPctComplete values in this service on a later pull.

## Methods

- Snapshot: Capital Project Management System (Capital_Project_Management_System_view, ArcGIS FeatureServer layers 1 Lines, 2 Polygons, 3 Countywide, 4 Points), Metropolitan Government of Nashville and Davidson County, pulled December 14, 2026; server counts and pulled rows match per layer (657, 99, 64, 636; 1,456 total). The December 13 verified count was 1,461; the change of 5 rows is labeled derived.
- Unit: one row is one project record as published in one geometry layer. There is no project ID field. All rows are kept; name-plus-department pairs (1,361 unique) are reported so the maximum possible overlap is visible.
- Budgets: null and zero are treated as no budget recorded and excluded from every rate denominator. Drift uses only rows with both budgets above zero (271 rows). Spent-versus-revised uses only rows with a revised budget above zero (335 rows). All-row sums are printed only with their coverage and are never divided by each other.
- ProjectPctComplete: values outside 0 to 100 (1 row, value 1,000,000) are excluded from percent-complete statistics; 424 valid rows remain.
- Council districts: multi-value strings split, tokens normalised to integers; counts are mentions (1,667), not rows.
- Small counts: groups under about 30 rows are flagged where they appear (Cancelled status 7 rows; East Bank 11 rows and General Services 15 rows in the matched bases; six departments with 2 rows or fewer).
- Causality: no causal claim is made. The brief describes published rows, fields, and matched-basis rates; it does not attribute drift or spending pace to department practice, project difficulty, or schedule, because the service records none of those as a comparable field.
- Full audit, join-hygiene, and verification records: verification.md and sources.md in this package; every figure reproduces from data/capital_raw.csv.
