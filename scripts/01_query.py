import json, csv, urllib.parse, urllib.request
from collections import Counter

def match(field, value):
    return {"op": "=", "content": {"field": field, "value": value}}

filters = {"op": "and", "content": [
    match("cases.project.project_id", "TARGET-ALL-P2"),
    match("data_type", "Gene Expression Quantification"),
    match("analysis.workflow_type", "STAR - Counts"),
]}

params = urllib.parse.urlencode({
    "filters": json.dumps(filters),
    "fields": "file_id,cases.submitter_id,cases.samples.sample_type",
    "size": 5000,
})

url = "https://api.gdc.cancer.gov/files?" + params
with urllib.request.urlopen(url) as response:
    hits = json.load(response)["data"]["hits"]

rows = []
for h in hits:
    case = h["cases"][0]
    types = ";".join(s["sample_type"] for s in case["samples"])
    rows.append([h["file_id"], case["submitter_id"], types])

with open("results/sample_list.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["file_id", "patient_id", "sample_type"])
    writer.writerows(rows)

print("Total files:", len(rows))
for name, count in Counter(r[2] for r in rows).most_common():
    print(count, name)
