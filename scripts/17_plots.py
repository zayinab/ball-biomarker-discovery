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
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, roc_auc_score

# average each patient's out-of-fold probability over 10 repeats
total = np.zeros(len(y))
for train, test in cv.split(X, y):
    model.fit(X.iloc[train], y[train])
    total[test] += model.predict_proba(X.iloc[test])[:, 1]
prob = total / 10

fpr, tpr, _ = roc_curve(y, prob)
plt.figure(figsize=(5, 5))
plt.plot(fpr, tpr, label=f"AUC = {roc_auc_score(y, prob):.2f}")
plt.plot([0, 1], [0, 1], "--", color="grey")
plt.xlabel("False positive rate")
plt.ylabel("True positive rate")
plt.title("Cross-validated ROC (AALL0232, n=56)")
plt.legend()
plt.savefig("figures/roc_curve.png", dpi=300, bbox_inches="tight")

res = pd.read_csv("results/deseq2_AALL0232.csv").dropna(subset=["padj"])
sig = (res["padj"] < 0.05) & (res["log2FoldChange"].abs() > 1)
plt.figure(figsize=(6, 5))
plt.scatter(res["log2FoldChange"], -np.log10(res["padj"]),
            c=np.where(sig, "firebrick", "grey"), s=6)
plt.xlabel("log2 fold change (Relapse vs NoRelapse)")
plt.ylabel("-log10 adjusted p-value")
plt.title("Differential expression, AALL0232")
plt.savefig("figures/volcano.png", dpi=300, bbox_inches="tight")
print("Plots saved")
