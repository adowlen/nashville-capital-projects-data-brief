import json, os, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
s = json.load(open("stats.json"))
CHAR, AMBER, TEAL = "#23272e", "#e8a33d", "#2a9d8f"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": CHAR, "axes.edgecolor": "#999999",
                     "axes.labelcolor": CHAR, "xtick.color": CHAR, "ytick.color": CHAR})
def barh(items, title, xlabel, fname, color=TEAL, fmt="{:,}"):
    labels = ["\n".join(textwrap.wrap(i[0], 30)) for i in items][::-1]
    vals = [i[1] for i in items][::-1]
    fig, ax = plt.subplots(figsize=(9, 0.62*len(items)+1.8))
    ax.barh(labels, vals, color=color)
    for i, v in enumerate(vals):
        ax.text(v, i, " " + fmt.format(v), va="center", fontsize=10)
    ax.set_xlim(0, max(vals)*1.22); ax.set_xlabel(xlabel); ax.set_title(title, loc="left", fontsize=13, weight="bold")
    ax.spines[["top", "right"]].set_visible(False); fig.tight_layout()
    fig.savefig(f"charts/{fname}", dpi=160); plt.close(fig); print(fname)
barh([(x["status"], x["rows"]) for x in s["by_status"]],
     "Capital projects by status, all 1,456 rows",
     "Project rows by ProjectStatus as recorded, snapshot 2026-12-14",
     "chart_status_counts.png")
barh([(d["department"], d["rows"]) for d in s["by_department"][:8]],
     "Capital projects by department, top 8 of 20 departments",
     "Project rows by Department as recorded, snapshot 2026-12-14",
     "chart_department_counts.png", color=AMBER)
# drift / spent-vs-revised by department on matched bases (departments with a drift basis >= 10 rows)
items = [(d["department"], d["spent_pct_of_revised_on_rev_basis_derived"]) for d in s["by_department"]
         if d["spent_pct_of_revised_on_rev_basis_derived"] is not None]
items = sorted(items, key=lambda x: -x[1])[:8]
barh(items, "Spent as % of revised budget, by department (matched basis)",
     "TotalSpentToDate / RevisedBudget (%), rows with RevisedBudget > 0 only, snapshot 2026-12-14",
     "chart_spent_pct_revised_by_department.png", color=TEAL, fmt="{:.1f}%")
