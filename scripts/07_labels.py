import pandas as pd

clin = pd.read_csv("results/ball_clinical.csv",
                   keep_default_na=False, na_values=[""])
files = pd.read_csv("results/diagnosis_samples.csv")

labels = {"Relapse": "Relapse",
          "None": "NoRelapse",
          "Censored": "NoRelapse"}
clin["group"] = clin["First Event"].map(labels)
clin = clin.dropna(subset=["group"])

# keep one file per patient
files = files.sort_values("file_id").drop_duplicates("patient_id")

data = files.merge(clin, left_on="patient_id", right_on="TARGET USI")

print(data["group"].value_counts())
print()
print(data.groupby("group")["Event Free Survival Time in Days"].describe())

cols = ["file_id", "patient_id", "group", "Event Free Survival Time in Days"]
data[cols].to_csv("results/metadata.csv", index=False)
