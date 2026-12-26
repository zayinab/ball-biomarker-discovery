import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import RepeatedStratifiedKFold, cross_validate

counts = pd.read_csv("data/count_matrix.csv", index_col=0)
meta = pd.read_csv("results/metadata_final.csv")
clin = pd.read_csv("results/ball_clinical.csv")

ids = clin.loc[clin["Protocol"] == "AALL0232", "TARGET USI"]
meta = meta[meta["patient_id"].isin(ids)]

X = counts[meta["patient_id"]].T
X = np.log2(X.div(X.sum(axis=1), axis=0) * 1e6 + 1)
X = X.loc[:, X.mean() > 1]
y = (meta["group"] == "Relapse").astype(int).values

model = Pipeline([
    ("select", SelectKBest(f_classif, k=50)),
    ("rf", RandomForestClassifier(n_estimators=500,
                                  class_weight="balanced", random_state=1)),
])
cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=1)
scores = cross_validate(model, X, y, cv=cv,
                        scoring=["roc_auc", "balanced_accuracy"])

print("Patients:", len(y), "Relapse:", y.sum())
for m in ["roc_auc", "balanced_accuracy"]:
    s = scores["test_" + m]
    print(m, round(s.mean(), 3), "+/-", round(s.std(), 3))

import matplotlib
matplotlib.use("Agg")
import seaborn as sns

cand = pd.read_csv("results/candidate_genes.csv", index_col=0)
Z = X[cand.index]
Z = (Z - Z.mean()) / Z.std()
Z.columns = cand["gene"].values

order = np.argsort(y)
Z = Z.iloc[order]
colors = pd.Series(np.where(y[order] == 1, "firebrick", "steelblue"),
                   index=Z.index, name="group")

g = sns.clustermap(Z.T, col_colors=colors, col_cluster=False,
                   cmap="vlag", center=0, figsize=(10, 7),
                   xticklabels=False)
g.savefig("figures/heatmap_top20.png", dpi=300)
print("Heatmap saved")
