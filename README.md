# Relapse-associated gene expression in high-risk pediatric B-ALL

## Question
Can gene expression at diagnosis distinguish relapse from non-relapse
in high-risk B-ALL?

## Data
TARGET-ALL-P2 (GDC, open access), diagnosis bone marrow RNA-seq.
Final set: 56 patients from protocol AALL0232 (34 relapse, 22 no relapse).
"No relapse" required at least 5 years of event-free follow-up.

## Confounder found and fixed
The first analysis (96 patients) gave 3,657 differential genes. All
no-relapse patients came from the high-risk trial (AALL0232), while 40
relapse patients came from the standard-risk trial (AALL0331). The analysis
was therefore restricted to AALL0232.

## Methods
- DESeq2 (design: ~ subtype + group), GDC unstranded STAR counts
- Random Forest with 50 genes selected inside each training fold
- 5-fold cross-validation, 10 repeats
- Permutation test (200 shuffles)

## Results
- Differential genes (adjusted p < 0.05): 842 up, 406 down in relapse
- ROC-AUC: 0.79 +/- 0.13
- Balanced accuracy: 0.72 +/- 0.12
- Permutation test: AUC 0.815 vs shuffled mean 0.493 (p = 0.005)

![ROC curve](figures/roc_curve.png)
![Volcano plot](figures/volcano.png)

## Limitations
- Small sample size
- No independent validation yet
- Relapse-enriched cohort, so results may not apply to all patients
- Subtype may still influence the Random Forest
- Genes are candidates, not validated clinical biomarkers
