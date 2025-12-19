
data_table = readtable('lrt.table.txt');
gene_name=string(table2array(data_table(:,1)));
logFC=table2array(data_table(:,2));
logCPM=table2array(data_table(:,3));
logRatio=table2array(data_table(:,4));
pvalue=table2array(data_table(:,5));
FDR=table2array(data_table(:,6));
clear data_table
Nlog10pvalue=-log10(pvalue);

data_table = readtable('gene.filtered.count.txt');
count_data=table2array(data_table);
clear data_table
data_table = readtable('gene.filtered.normalized_count.txt');
normalized_data=table2array(data_table);
clear data_table

log_count=log2(count_data+1);
log_count_zvalue=(log_count-repmat(mean(log_count,2),1,size(log_count,2)))./repmat(std(log_count')',1,size(log_count,2));
log_data=log2(normalized_data+1);
log_data_zvalue=(log_data-repmat(mean(log_data,2),1,size(log_data,2)))./repmat(std(log_data')',1,size(log_data,2));

figure(1)
subplot(1,2,1)
scatter(log10(mean(count_data,2)),log10(var(count_data')))
subplot(1,2,2)
scatter(log10(mean(normalized_data,2)),log10(var(normalized_data')))

FDRcutoff=0.01;
logFCcutoff=1;
upDEindex=FDR<0.01&logFC>logFCcutoff;
downDEindex=FDR<0.01&logFC<-logFCcutoff;
upDEindex2=find(upDEindex);
downDEindex2=find(downDEindex);

figure(2)
scatter(logFC(~upDEindex&~downDEindex),Nlog10pvalue(~upDEindex&~downDEindex),'k.')
hold on
scatter(logFC(upDEindex),Nlog10pvalue(upDEindex),'r.')
scatter(logFC(downDEindex),Nlog10pvalue(downDEindex),'b.')

figure(3)
scatter(logCPM(~upDEindex&~downDEindex),logFC(~upDEindex&~downDEindex),'k.')
hold on
scatter(logCPM(upDEindex),logFC(upDEindex),'r.')
scatter(logCPM(downDEindex),logFC(downDEindex),'b.')

DEindex=find(FDR<0.01&(logFC>1|logFC<-1));
[~,sortIndex]=sort(logFC(DEindex),'descend');
figure(4)
imagesc(log_data_zvalue(DEindex(sortIndex),:))
colormap jet
clim([-3 3])

figure(5)
imagesc(log_count_zvalue(DEindex(sortIndex),:))
colormap jet
clim([-3 3])

ofile = fopen(['DEG_fdr',num2str(FDRcutoff),'lfc',num2str(logFCcutoff),'up.txt'],'w');
for i=1:size(upDEindex2,1)
    fprintf(ofile,'%s\n',gene_name(upDEindex2(i)));
end
fclose(ofile);
ofile = fopen(['DEG_fdr',num2str(FDRcutoff),'lfc',num2str(logFCcutoff),'down.txt'],'w');
for i=1:size(downDEindex2,1)
    fprintf(ofile,'%s\n',gene_name(downDEindex2(i)));
end
fclose(ofile);

