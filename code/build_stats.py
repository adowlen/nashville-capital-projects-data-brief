import pandas as pd, numpy as np, json, os
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
df = pd.read_csv("data/capital_raw.csv")
pull = json.load(open("data/pull_log.json"))
N = len(df)
def r2(x): return round(float(x), 2)
def pct(n, d): return round(100*float(n)/float(d), 2) if d else None
def money(s): return round(float(s.sum()), 2)
for c in ["InitialBudget","RevisedBudget","TotalSpentToDate","CurrentAmountFunded","TotalFundsCommitted","ProjectPctComplete"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
# dates are epoch milliseconds in the service
dates = {}
for c in ["EstStartDate","EstFinishDate","ActStartDate","ActFinishDate"]:
    d = pd.to_datetime(df[c], unit="ms", errors="coerce")
    dates[c] = {"non_null": int(d.notna().sum()), "min": str(d.min().date()) if d.notna().any() else None,
                "max": str(d.max().date()) if d.notna().any() else None}
# drift basis: both budgets > 0
both = df[(df.InitialBudget > 0) & (df.RevisedBudget > 0)].copy()
both["drift"] = both.RevisedBudget - both.InitialBudget
drift = {"basis_rows": int(len(both)), "basis_note": "rows with InitialBudget > 0 AND RevisedBudget > 0 only; null and zero budgets are treated as no budget recorded and excluded",
         "initial_sum": money(both.InitialBudget), "revised_sum": money(both.RevisedBudget),
         "drift_dollars_derived": r2(both.RevisedBudget.sum() - both.InitialBudget.sum()),
         "drift_pct_derived": pct(both.RevisedBudget.sum() - both.InitialBudget.sum(), both.InitialBudget.sum()),
         "rows_revised_up": int((both.drift > 0).sum()), "rows_revised_down": int((both.drift < 0).sum()),
         "rows_unchanged": int((both.drift == 0).sum()),
         "median_drift_dollars": r2(both.drift.median())}
# spent vs revised basis: RevisedBudget > 0 (spent null treated as 0 recorded? report both)
rev = df[df.RevisedBudget > 0].copy()
spent_rev = {"basis_rows": int(len(rev)), "revised_sum": money(rev.RevisedBudget),
             "spent_sum_spent_null_as_recorded_sum": money(rev.TotalSpentToDate),
             "spent_pct_of_revised_derived": pct(rev.TotalSpentToDate.sum(), rev.RevisedBudget.sum()),
             "rows_spent_over_revised": int((rev.TotalSpentToDate > rev.RevisedBudget).sum()),
             "rows_spent_null": int(rev.TotalSpentToDate.isna().sum())}
# departments
dept_rows = []
for dept, g in df.groupby(df.Department.fillna("<null>")):
    gb = g[(g.InitialBudget > 0) & (g.RevisedBudget > 0)]
    gr = g[g.RevisedBudget > 0]
    dept_rows.append({"department": dept, "rows": int(len(g)), "share_pct": pct(len(g), N),
        "initial_sum_all_rows": money(g.InitialBudget), "revised_sum_all_rows": money(g.RevisedBudget),
        "spent_sum_all_rows": money(g.TotalSpentToDate),
        "drift_basis_rows": int(len(gb)),
        "drift_pct_derived_on_basis": pct(gb.RevisedBudget.sum() - gb.InitialBudget.sum(), gb.InitialBudget.sum()) if len(gb) and gb.InitialBudget.sum() else None,
        "spent_pct_of_revised_on_rev_basis_derived": pct(gr.TotalSpentToDate.sum(), gr.RevisedBudget.sum()) if len(gr) and gr.RevisedBudget.sum() else None})
dept_rows.sort(key=lambda x: -x["rows"])
# status
status_rows = []
for st, g in df.groupby(df.ProjectStatus.fillna("<null>")):
    status_rows.append({"status": st, "rows": int(len(g)), "share_pct": pct(len(g), N),
        "initial_sum": money(g.InitialBudget), "revised_sum": money(g.RevisedBudget), "spent_sum": money(g.TotalSpentToDate)})
status_rows.sort(key=lambda x: -x["rows"])
# pct complete valid 0-100 only (one 1,000,000 outlier excluded, see audit)
pctc_valid = df[(df.ProjectPctComplete >= 0) & (df.ProjectPctComplete <= 100)].ProjectPctComplete
pctc_stats = {"non_null_all": int(df.ProjectPctComplete.notna().sum()), "valid_0_100_rows": int(len(pctc_valid)),
    "excluded_over_100_rows": int((df.ProjectPctComplete > 100).sum()),
    "mean_valid_derived": r2(pctc_valid.mean()), "median_valid": r2(pctc_valid.median()),
    "at_100_rows": int((pctc_valid == 100).sum()), "at_0_rows": int((pctc_valid == 0).sum())}
# council districts exploded mentions
mentions = Counter(); multi = 0; with_cd = 0
for v in df.CouncilDistricts.dropna():
    parts = [p.strip() for p in str(v).split(",") if p.strip()]
    if parts: with_cd += 1
    if len(parts) > 1: multi += 1
    for p in parts: mentions[int(p)] += 1
district_rows = [{"district": k, "mentions": int(v), "share_of_mentions_pct": pct(v, sum(mentions.values()))} for k, v in mentions.most_common()]
# pairs / duplicates
pairs = list(zip(df.ProjectName.fillna("").astype(str).str.strip(), df.Department.fillna("").astype(str).str.strip()))
pair_counts = Counter(pairs)
stats = {
 "dataset": "Capital Project Management System (Capital_Project_Management_System_view, ArcGIS FeatureServer layers 1-4: Lines, Polygons, Countywide, Points), Metropolitan Government of Nashville and Davidson County (services2.arcgis.com/HdTo6HJqh92wn4D8)",
 "snapshot_date": "2026-12-14", "rows": N, "server_count_total": pull["server_count_total"],
 "by_layer": {k: {"server_count": v["server_count"], "pulled_rows": v["pulled_rows"]} for k, v in pull["layers"].items()},
 "by_layer_name": {name: int(n) for name, n in df._layer_name.value_counts().items()},
 "verified_count_2026_12_13": 1461, "count_change_since_verification_derived": N - 1461,
 "unit": "one row = one capital project record as published in one of the four geometry layers. All rows are kept as the published unit; there is no project ID field.",
 "duplicates": {"unique_name_department_pairs": int(len(set(pairs))), "rows_in_duplicate_pairs": int(sum(1 for p in pairs if pair_counts[p] > 1)),
   "pairs_appearing_more_than_once": int(sum(1 for v in pair_counts.values() if v > 1)),
   "exact_duplicate_rows_excluding_ids_and_layer": int(df.duplicated(subset=[c for c in df.columns if c not in ("OBJECTID","GlobalID","_layer_id","_layer_name")]).sum()),
   "handling": "all rows kept as published; pair counts are reported alongside row counts so a reader can see the maximum possible overlap. Exact duplicate rows excluding IDs and layer: see value."},
 "overall_budgets_all_rows": {"initial_sum_all_rows": money(df.InitialBudget), "revised_sum_all_rows": money(df.RevisedBudget),
   "spent_sum_all_rows": money(df.TotalSpentToDate), "funded_current_sum_all_rows": money(df.CurrentAmountFunded),
   "committed_sum_all_rows": money(df.TotalFundsCommitted),
   "warning": "these all-row sums cover different row sets per field (RevisedBudget is null on 428 rows and zero on 693; TotalSpentToDate is null on 222) and must NOT be divided by each other. Rates in this brief use the stated matched bases below."},
 "budget_field_coverage": {c: {"null": int(df[c].isna().sum()), "zero": int((df[c]==0).sum()), "positive": int((df[c]>0).sum())} for c in ["InitialBudget","RevisedBudget","TotalSpentToDate","CurrentAmountFunded","TotalFundsCommitted"]},
 "drift_both_budgets_positive": drift,
 "spent_vs_revised_revised_positive": spent_rev,
 "spent_vs_initial_initial_positive": {"basis_rows": int((df.InitialBudget>0).sum()), "initial_sum": money(df[df.InitialBudget>0].InitialBudget),
   "spent_sum": money(df[df.InitialBudget>0].TotalSpentToDate), "spent_pct_of_initial_derived": pct(df[df.InitialBudget>0].TotalSpentToDate.sum(), df[df.InitialBudget>0].InitialBudget.sum())},
 "by_status": status_rows,
 "by_department": dept_rows,
 "distinct_departments": int(df.Department.nunique()),
 "top3_departments_rows": int(sum(d["rows"] for d in dept_rows[:3])), "top3_departments_share_pct": pct(sum(d["rows"] for d in dept_rows[:3]), N),
 "complete_rows": int((df.ProjectStatus=="Complete").sum()), "complete_share_pct": pct((df.ProjectStatus=="Complete").sum(), N),
 "in_progress_rows": int((df.ProjectStatus=="In Progress").sum()),
 "pct_complete": pctc_stats,
 "council_districts": {"handling": "CouncilDistricts is a comma-separated string on some rows and zero-padded inconsistently ('06' and '6' both appear). Counts here split multi-value strings and normalise each token to an integer district number. These are mentions, not rows: a multi-district project counts once per district listed, so mentions sum to more than the row count and are never added back to row totals.",
   "rows_with_district": int(with_cd), "rows_blank_or_null": int(N - with_cd), "multi_district_rows": int(multi),
   "total_mentions": int(sum(mentions.values())), "distinct_districts": int(len(mentions)), "top_districts": district_rows[:10], "all_districts": district_rows},
 "dates_epoch_ms": dates,
 "category_counts": {str(k): int(v) for k, v in df.ProjectCategory.fillna("<null>").value_counts().items()},
 "phase_counts": {str(k): int(v) for k, v in df.ProjectPhase.fillna("<null>").value_counts().items()},
 "human_scale_derived": {"one_in_x_projects_complete": round(N/int((df.ProjectStatus=="Complete").sum()), 2),
   "complete_share_pct": pct((df.ProjectStatus=="Complete").sum(), N),
   "spent_pct_of_revised_on_matched_basis": spent_rev["spent_pct_of_revised_derived"]},
 "internal_control": "status counts, department counts, and layer counts each sum to the full row count exactly; district mentions are a separate exploded count and are excluded from that control",
}
assert sum(s["rows"] for s in status_rows) == N and sum(d["rows"] for d in dept_rows) == N and sum(df._layer_name.value_counts()) == N
json.dump(stats, open("stats.json", "w"), indent=1)
print(json.dumps(stats, indent=1)[:6000])
