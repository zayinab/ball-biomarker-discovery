import json, urllib.parse, urllib.request

filters = {"op": "and", "content": [
    {"op": "=", "content": {"field": "cases.project.project_id",
                            "value": "TARGET-ALL-P2"}},
    {"op": "=", "content": {"field": "data_type",
                            "value": "Clinical Supplement"}},
]}

params = urllib.parse.urlencode({
    "filters": json.dumps(filters),
    "fields": "file_id,file_name,access",
    "size": 100,
})

url = "https://api.gdc.cancer.gov/files?" + params
with urllib.request.urlopen(url) as response:
    hits = json.load(response)["data"]["hits"]

for h in hits:
    print(h["access"], h["file_id"], h["file_name"])
