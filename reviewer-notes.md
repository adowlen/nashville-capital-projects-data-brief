# Reviewer notes - Nashville Capital Projects, 2026-12-14

## Thesis (story gate 13.1, recorded before the full analysis run)
Nashville's capital program, as published in the Capital Project Management System, shows revised budgets, funding and spending concentrated in a small number of departments and statuses, with measurable drift between initial and revised budgets and a share of projects whose spending is well below their revised budgets.

Post-analysis note: the findings serve the thesis in substance (row concentration, 7.04 percent matched-basis drift, 21.73 percent matched-basis spending), with one qualification the brief states prominently: revised budgets are published for only 335 of 1,456 rows and only four departments, so part of the concentration is a coverage pattern in the published fields, not only a program pattern.

## Claims most likely to be challenged
- Any program-wide reading of the drift or spending rates: both rest on matched bases (271 and 335 rows) drawn from only four departments. Metro Water Services ($1,554,927,218.89 initial, $832,487,751.64 spent, 73 rows) and Metro Nashville Public Schools ($553,094,810.00 initial, 192 rows) publish no revised budget above zero. The brief states this before presenting either rate and never divides all-row sums by each other (all-row spent $1,304,983,591.70 against all-row revised $346,891,449.22 would be a meaningless ratio).
- The row unit: there is no project ID. Name-plus-department pairs give 1,361 unique pairs in 1,456 rows; 54 pairs repeat, covering 149 rows, and there are 0 exact duplicate rows. A project recorded in two geometry layers under the same name and department would count twice here; the brief keeps all rows as published and reports the pair count.
- The total moved between verification and pull: 1,461 rows on December 13 (Lines 662) against 1,456 on December 14 (Lines 657). Figures are the December 14 snapshot throughout.
- District counts are mentions from splitting a comma-separated, inconsistently zero-padded string, not rows and not a spatial join; a multi-district project counts once per district listed.

## Checks that could not be completed
- No comparison against Metro's adopted capital budget or capital improvements budget documents was performed in this package, so nothing here reconciles the system's initial-budget total ($3,626,847,726.59 over 1,150 positive rows) with an adopted program total.
- ProjectPctComplete could not be used as the progress measure: it is recorded on only 425 rows and carries an out-of-range value; spent-versus-revised on the matched basis is used instead, as the task specified.
- Cold reader: PENDING (parent handles). Hero: PENDING (parent handles).

## Surprises
- RevisedBudget coverage is the story inside the story: null on 428 rows (61 of 64 Countywide, 304 of 636 Points) and zero on 693 more, so the matched bases are a small, department-skewed subset.
- One ProjectPctComplete value is 1,000,000 (Various Schools, Countywide layer); the valid range otherwise runs 0 to 100 with a median of 21.5.
- On the drift basis, most projects do not move: 185 of 271 rows have identical initial and revised budgets, and the median drift is $0.00; the 7.04 percent aggregate drift comes from 55 rows revised up against 31 revised down.
- Metro Nashville Public Schools rows record no spending to date in this service (spent sum $0.00 over 192 rows) - reported as recorded, not interpreted.
