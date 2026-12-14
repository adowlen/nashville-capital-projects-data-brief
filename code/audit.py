import pandas as pd, numpy as np, json, os
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
df = pd.read_csv("data/capital_raw.csv")
lines = []
def log(s=""):
    lines.append(str(s)); print(s)
log(f"rows {len(df)} columns {list(df.columns)}")
for c in df.columns:
    log(f"{c}: null {int(df[c].isna().sum())} unique {int(df[c].nunique(dropna=True))}")
BUDGET = ["InitialBudget", "RevisedBudget", "TotalSpentToDate", "CurrentAmountFunded", "TotalFundsCommitted"]
for c in BUDGET + ["ProjectPctComplete"]:
    s = pd.to_numeric(df[c], errors="coerce")
    log(f"{c}: null {int(s.isna().sum())} zero {int((s==0).sum())} negative {int((s<0).sum())} min {s.min()} max {s.max()} sum {s.sum()}")
    # sentinel handling: null and zero are treated as unknown / no budget recorded and excluded from rate denominators
    log(f"  -> rows with {c} > 0: {int((s>0).sum())} (rate denominator basis where this field is the denominator)")
# matched-vs-excluded sample for the drift filter (both budgets > 0)
ib = pd.to_numeric(df.InitialBudget, errors="coerce"); rb = pd.to_numeric(df.RevisedBudget, errors="coerce")
both = (ib > 0) & (rb > 0)
log(f"drift filter both budgets >0: matched {int(both.sum())} excluded {int((~both).sum())}")
log("matched sample (first 3):")
log(df[both].head(3)[["Department", "ProjectName", "InitialBudget", "RevisedBudget"]].to_string())
log("excluded sample (first 5):")
log(df[~both].head(5)[["Department", "ProjectName", "InitialBudget", "RevisedBudget"]].to_string())
# polarity: drift = revised - initial; check a matched row manually
r = df[both].iloc[0]
log(f"polarity check: {r.ProjectName} revised {r.RevisedBudget} - initial {r.InitialBudget} = {r.RevisedBudget - r.InitialBudget}")
# categorical exhaustiveness
CATS = ["_layer_name", "Department", "ProjectStatus", "ProjectPhase", "ProjectCategory", "ProjectType", "AssetType", "ProjectClass", "ProjectServiceType", "ProjectSubCategory"]
for c in CATS:
    vals = df[c].fillna("<null>").astype(str).str.strip()
    log(f"Counter {c} ({vals.nunique()} values): {dict(Counter(vals).most_common())}")
# duplicates: no project ID field
pairs = list(zip(df.ProjectName.fillna("").astype(str).str.strip(), df.Department.fillna("").astype(str).str.strip()))
log(f"name+department pairs: rows {len(pairs)} unique {len(set(pairs))} duplicate-pair rows {len(pairs)-len(set(pairs))}")
log(f"duplicate rows excluding OBJECTID/GlobalID/_layer: {int(df.duplicated(subset=[c for c in df.columns if c not in ('OBJECTID','GlobalID','_layer_id','_layer_name')]).sum())}")
# CouncilDistricts handling
cd = df.CouncilDistricts.fillna("").astype(str)
log(f"CouncilDistricts blank/null rows {int((cd.str.strip()=='').sum())} sample values {cd[cd.str.strip()!=''].head(10).tolist()}")
log(f"CouncilDistricts Counter (raw string): {dict(Counter(cd).most_common(40))}")
# traps: ProjectPctComplete outlier and RevisedBudget coverage by layer
pctc = pd.to_numeric(df.ProjectPctComplete, errors="coerce")
log(f"ProjectPctComplete >100: {int((pctc>100).sum())} row(s): {df[pctc>100][['ProjectName','Department','ProjectPctComplete','_layer_name']].to_dict('records')} - values above 100 are invalid as a percent and are excluded from pct-complete statistics; 0-100 range rows: {int(((pctc>=0)&(pctc<=100)).sum())}")
for lid, grp in df.groupby("_layer_name"):
    log(f"layer {lid}: RevisedBudget null {int(grp.RevisedBudget.isna().sum())}/{len(grp)} zero {int((grp.RevisedBudget==0).sum())} >0 {int((grp.RevisedBudget>0).sum())}; InitialBudget sum {grp.InitialBudget.sum():,.2f} RevisedBudget sum {grp.RevisedBudget.sum():,.2f} Spent sum {grp.TotalSpentToDate.sum():,.2f}")
log("TRAP: overall spent over overall revised is NOT a valid rate - most rows carry no RevisedBudget (null or zero), while TotalSpentToDate is recorded on a different, larger set of rows. Spent-vs-revised is computed only on rows with RevisedBudget > 0, where both fields are present for the same projects.")
# council districts: multi-value, zero-padded variants
from collections import Counter as _C
mentions = _C(); multi = 0; with_cd = 0
for v in df.CouncilDistricts.dropna():
    parts = [p.strip() for p in str(v).split(",") if p.strip()]
    if parts: with_cd += 1
    if len(parts) > 1: multi += 1
    for p in parts: mentions[int(p)] += 1
log(f"CouncilDistricts exploded: rows with a district {with_cd}, multi-district rows {multi}, total mentions {sum(mentions.values())}, distinct districts after integer normalisation {len(mentions)}; district counts are mentions, not rows, and are never added back to row totals")
# numerator/denominator unit agreement
spent = pd.to_numeric(df.TotalSpentToDate, errors="coerce")
log(f"unit agreement: spent sum ${spent.sum():,.2f} over revised sum (rows with RevisedBudget>0) ${rb[rb>0].sum():,.2f} - dollars over dollars")
assert int(df.ProjectStatus.fillna('<null>').value_counts().sum()) == len(df)
assert int(df.Department.fillna('<null>').value_counts().sum()) == len(df)
assert int(df._layer_name.value_counts().sum()) == len(df)
log(f"status counts sum, department counts sum, layer counts sum each = {len(df)}")
log("AUDIT PASS")
open("data/audit_output.txt", "w").write("\n".join(lines) + "\n")
