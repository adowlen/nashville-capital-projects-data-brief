import csv, json, os
from collections import Counter
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
rows = list(csv.DictReader(open("data/capital_raw.csv")))
stats = json.load(open("stats.json"))
def f(v):
    try: return float(v)
    except: return None
checks = {}
checks["rows"] = len(rows) == stats["rows"]
checks["by_layer"] = Counter(r["_layer_name"] for r in rows) == Counter(stats["by_layer_name"])
checks["status_counts"] = Counter(r["ProjectStatus"] for r in rows) == Counter({x["status"]: x["rows"] for x in stats["by_status"]})
init_sum = round(sum(f(r["InitialBudget"]) or 0 for r in rows), 2)
checks["initial_sum"] = abs(init_sum - stats["overall_budgets_all_rows"]["initial_sum_all_rows"]) < 0.01
rev_sum = round(sum(f(r["RevisedBudget"]) or 0 for r in rows), 2)
checks["revised_sum"] = abs(rev_sum - stats["overall_budgets_all_rows"]["revised_sum_all_rows"]) < 0.01
spent_sum = round(sum(f(r["TotalSpentToDate"]) or 0 for r in rows), 2)
checks["spent_sum"] = abs(spent_sum - stats["overall_budgets_all_rows"]["spent_sum_all_rows"]) < 0.01
both = [r for r in rows if (f(r["InitialBudget"]) or 0) > 0 and (f(r["RevisedBudget"]) or 0) > 0]
drift_pct = round(100*(sum(f(r["RevisedBudget"]) for r in both) - sum(f(r["InitialBudget"]) for r in both)) / sum(f(r["InitialBudget"]) for r in both), 2)
checks["drift_basis_rows"] = len(both) == stats["drift_both_budgets_positive"]["basis_rows"]
checks["drift_pct"] = drift_pct == stats["drift_both_budgets_positive"]["drift_pct_derived"]
rev = [r for r in rows if (f(r["RevisedBudget"]) or 0) > 0]
sp = round(100*sum(f(r["TotalSpentToDate"]) or 0 for r in rev) / sum(f(r["RevisedBudget"]) for r in rev), 2)
checks["spent_pct_revised_matched"] = sp == stats["spent_vs_revised_revised_positive"]["spent_pct_of_revised_derived"]
pairs = Counter((r["ProjectName"].strip(), r["Department"].strip()) for r in rows)
checks["unique_pairs"] = len(pairs) == stats["duplicates"]["unique_name_department_pairs"]
mentions = Counter()
for r in rows:
    v = (r["CouncilDistricts"] or "").strip()
    if v:
        for p in v.split(","):
            if p.strip(): mentions[int(p.strip())] += 1
checks["district_mentions"] = sum(mentions.values()) == stats["council_districts"]["total_mentions"] and len(mentions) == stats["council_districts"]["distinct_districts"]
checks["pct_complete_valid"] = sum(1 for r in rows if f(r["ProjectPctComplete"]) is not None and 0 <= f(r["ProjectPctComplete"]) <= 100) == stats["pct_complete"]["valid_0_100_rows"]
out = {"checks": checks, "pass": all(checks.values()),
       "recomputed": {"rows": len(rows), "initial_sum": init_sum, "revised_sum": rev_sum, "spent_sum": spent_sum,
                      "drift_basis_rows": len(both), "drift_pct": drift_pct, "spent_pct_revised_matched": sp,
                      "unique_pairs": len(pairs), "district_mentions": sum(mentions.values())}}
json.dump(out, open("data/verify_independent_output.json", "w"), indent=1)
print(out)
assert out["pass"]
