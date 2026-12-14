# Nashville Capital Projects - 1,456 Published Projects, Revised Budgets on 335 (Machine Readable brief, 2026-12-14)

Analysis of Metro Nashville's Capital Project Management System (1,456 project rows across four ArcGIS geometry layers, pulled 2026-12-14): budget drift between initial and revised budgets on the 271 rows that publish both (revised $313,965,775.22 against initial $293,305,363.46, drift 7.04 percent, derived), spending against revised budgets on the 335 rows that publish a revised budget (21.73 percent, derived), and concentration by status, department, and council district. Budget fields cover different row sets, so every rate is computed on a stated matched basis and all-row sums are never divided by each other. There is no project ID field; all rows are kept as published, with 1,361 unique name-plus-department pairs reported.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before the full analysis) and challenge list
- charts/ - three data charts (matplotlib)
- hero.png - generated illustration with composited headline (hero-headline.txt, code/hero_composite.py) - added after this build
- code/ - pull_data.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - capital_raw.csv and capital_raw.csv.gz (1,456 rows), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests (plus standard library json, csv, os, time, gzip, shutil)
- audit.py: pandas, numpy (plus standard library json, os, collections)
- build_stats.py: pandas, numpy (plus standard library json, os, collections)
- charts.py: matplotlib (plus standard library json, os, textwrap)
- verify_independent.py: standard library only (csv, json, os, collections)
- hero_composite.py: Pillow (plus standard library glob, os)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Nashville capital projects: 1,456 published projects, revised budgets on 335" (2026-12-14)

Part of Machine Readable: https://adowlen.github.io/machine-readable/
