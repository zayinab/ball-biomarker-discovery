import os, subprocess
import pandas as pd

meta = pd.read_csv("results/metadata.csv")

short = ((meta["group"] == "NoRelapse") &
         (meta["Event Free Survival Time in Days"] < 1825))
print("Removed for short follow-up:", short.sum())

meta = meta[~short]
print(meta["group"].value_counts())
meta.to_csv("results/metadata_final.csv", index=False)

os.makedirs("data/counts", exist_ok=True)
failed = []

for i, fid in enumerate(meta["file_id"], 1):
    path = f"data/counts/{fid}.tsv"
    if os.path.exists(path):
        continue
    result = subprocess.run([
        "curl", "-sfL", "--retry", "5", "--retry-all-errors",
        "-o", path + ".part",
        "https://api.gdc.cancer.gov/data/" + fid])
    if result.returncode == 0:
        os.rename(path + ".part", path)
    else:
        failed.append(fid)
    print(f"{i}/{len(meta)}", flush=True)

print("Failed:", len(failed))
