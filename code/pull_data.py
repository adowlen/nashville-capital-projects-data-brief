import requests, json, csv, os, time, gzip, shutil
BASE = "https://services2.arcgis.com/HdTo6HJqh92wn4D8/arcgis/rest/services/Capital_Project_Management_System_view/FeatureServer"
LAYERS = {1: "Lines", 2: "Polygons", 3: "Countywide", 4: "Points"}
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
all_rows, log_layers = [], {}
for lid, lname in LAYERS.items():
    url = f"{BASE}/{lid}"
    meta = requests.get(url, params={"f": "json"}, timeout=60).json()
    count = requests.get(url + "/query", params={"where": "1=1", "returnCountOnly": "true", "f": "json"}, timeout=60).json()["count"]
    rows, offset = [], 0
    while True:
        q = requests.get(url + "/query", params={"where": "1=1", "outFields": "*", "returnGeometry": "false",
                         "f": "json", "resultOffset": offset, "resultRecordCount": 1000,
                         "orderByFields": "OBJECTID"}, timeout=120).json()
        feats = q.get("features", [])
        rows += [f["attributes"] for f in feats]
        if not q.get("exceededTransferLimit") or not feats:
            break
        offset += len(feats)
    assert len(rows) == count, (lid, len(rows), count)
    for r in rows:
        r["_layer_id"] = lid; r["_layer_name"] = lname
    all_rows += rows
    log_layers[str(lid)] = {"layer_name": meta.get("name"), "server_count": count, "pulled_rows": len(rows),
                            "fields": [f["name"] for f in meta.get("fields", [])]}
    print(lname, len(rows), "server", count)
# unified fieldnames: union preserving first-seen order
fields = []
for r in all_rows:
    for k in r.keys():
        if k not in fields: fields.append(k)
with open("data/capital_raw.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(all_rows)
with open("data/capital_raw.csv", "rb") as f_in, gzip.open("data/capital_raw.csv.gz", "wb") as f_out:
    shutil.copyfileobj(f_in, f_out)
json.dump({"service": BASE, "layers": log_layers, "server_count_total": sum(v["server_count"] for v in log_layers.values()),
           "pulled_rows_total": len(all_rows), "pulled_at_unix": int(time.time())}, open("data/pull_log.json", "w"), indent=1)
print("pulled total", len(all_rows))
