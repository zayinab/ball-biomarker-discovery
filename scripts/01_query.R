library(TCGAbiolinks)

query <- GDCquery(
  project = "TARGET-ALL-P2",
  data.category = "Transcriptome Profiling",
  data.type = "Gene Expression Quantification",
  workflow.type = "STAR - Counts"
)

samples <- getResults(query)
print(nrow(samples))
print(table(samples$sample_type))
write.csv(samples[, c("cases", "sample_type")],
          "results/sample_list.csv", row.names = FALSE)
