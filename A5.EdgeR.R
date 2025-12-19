setwd('~/Desktop/Research/RNAseqPractice/GSE113761')
library("edgeR")
counts = read.table("gene.count.txt",sep="\t",row.names=1,header=T)

group<-factor( c(rep("WT",3), rep("KO",3) ) ) 
y = DGEList(counts=counts ,group=group,gene=rownames(counts))
d<-duplicated(y$genes)
y<-y[!d,]
keep <- filterByExpr(y)
y <- y[keep,,keep.lib.sizes=FALSE]
rownames(y$counts) <- t(y$genes)
y<-normLibSizes(y)
design<- model.matrix(~group)

fit<-glmQLFit(y,design)
qlf <- glmQLFTest(fit,coef=2)
topTags(qlf)
lrt <- glmLRT(fit)

write.table(topTags(lrt,nrow(lrt),sort.by="none")$table,file="lrt.table.txt",row.names=F)
write.table(y$counts,file="gene.filtered.count.txt",row.names=F)
write.table(cpm(y),file="gene.filtered.normalized_count.txt",row.names=F)

