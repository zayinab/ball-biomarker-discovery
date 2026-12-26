library(DESeq2)
library(ggplot2)

vsd <- readRDS("data/vsd.rds")
clin <- read.csv("results/ball_clinical.csv", check.names = FALSE)

p <- plotPCA(vsd, intgroup = "group", returnData = TRUE)
p$subtype <- clin[["ALL Molecular Subtype"]][
  match(colnames(vsd), clin[["TARGET USI"]])]

print(table(p$subtype, p$group, useNA = "ifany"))

g <- ggplot(p, aes(PC1, PC2, colour = subtype, shape = group)) +
  geom_point(size = 3)
ggsave("figures/pca_subtype.png", g, width = 9, height = 6)

p$cluster <- ifelse(p$PC1 < -25, "Left",
             ifelse(p$PC2 > 15, "Top", "Main"))
print(table(p$subtype, p$cluster, useNA = "ifany"))
