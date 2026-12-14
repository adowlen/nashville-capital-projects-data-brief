# Sources - Nashville Capital Projects, 2026-12-14

Per-figure source audit. Every figure in brief-draft.md traces to stats.json, which reproduces from data/capital_raw.csv via code/build_stats.py; code/verify_independent.py recomputes the decisive figures from the CSV with a separate standard-library implementation (12 checks, all PASS).

## Primary dataset
- Capital Project Management System, Capital_Project_Management_System_view, ArcGIS FeatureServer layers 1 (Lines), 2 (Polygons), 3 (Countywide), 4 (Points), Metropolitan Government of Nashville and Davidson County (NashvilleOpenData org, services2.arcgis.com/HdTo6HJqh92wn4D8). Pulled 2026-12-14 with code/pull_data.py; server counts match pulled rows per layer: Lines 657, Polygons 99, Countywide 64, Points 636; total 1,456 (data/pull_log.json).
- The 1,461 count for December 13, 2026 is the verified-live count recorded when the lead was chosen (Lines 662 at verification); the 5-row change, all in Lines, is derived from the two counts.
- Fields used: Department, ProjectName, AssetType, ProjectCategory, ProjectSubCategory, ProjectType, ProjectServiceType, ProjectStatus, ProjectPhase, CouncilDistricts, InitialBudget, RevisedBudget, TotalSpentToDate, CurrentAmountFunded, TotalFundsCommitted, ProjectPctComplete, ProjectClass, EstStartDate, EstFinishDate, ActStartDate, ActFinishDate (epoch milliseconds), plus the layer each row came from. No project ID field is published; layer 4 (Points) publishes no GlobalID.

## Figure-by-figure
- Rows by layer, status, department, category, phase: counts of published rows in data/capital_raw.csv (stats.json by_layer_name, by_status, by_department, category_counts, phase_counts). Internal control: each set sums to 1,456.
- Budget coverage (null / zero / positive per field): stats.json budget_field_coverage, from code/audit.py output data/audit_output.txt.
- All-row budget sums (initial $3,626,847,726.59; revised $346,891,449.22; spent $1,304,983,591.70; funded $78,204,602.00; committed $63,709,996.61): sums over all rows per field in stats.json overall_budgets_all_rows, printed only with coverage and never divided by each other.
- Drift: stats.json drift_both_budgets_positive - rows with InitialBudget > 0 and RevisedBudget > 0 (271 rows); initial $293,305,363.46, revised $313,965,775.22.
- Spent-versus-revised: stats.json spent_vs_revised_revised_positive - rows with RevisedBudget > 0 (335 rows); spent $75,391,119.75. Per-department matched-basis rates: stats.json by_department.
- Percent complete: stats.json pct_complete - 425 non-null, 1 value (1,000,000) excluded as outside 0-100, 424 valid rows.
- Council districts: stats.json council_districts - multi-value strings split, tokens normalised to integers; 1,667 mentions, 35 districts, 1,358 rows with a district, 137 multi-district rows.
- Duplicates: stats.json duplicates - 1,361 unique name-plus-department pairs, 54 pairs appearing more than once covering 149 rows, 0 exact duplicate rows excluding OBJECTID, GlobalID, and layer.
- Dates: stats.json dates_epoch_ms - epoch-millisecond fields converted to calendar dates.

## Derived figures
Labeled derived in the brief and computed in stats.json: drift dollars and percent ($20,660,411.76; 7.04 percent on the 271-row basis), spent as a share of revised budgets (21.73 percent on the 335-row basis, and per-department matched-basis rates), status and department shares of 1,456 rows, top-3 department share (87.16 percent), district mention shares, mean percent complete (38.88 on 424 valid rows), human-scale conversions (1 project in 3.22 recorded Complete; about 22 cents per revised dollar spent on the matched basis), and the 5-row count change since December 13.
