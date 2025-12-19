import os, glob

ifile = open("SRR_Acc_List.txt")
SRRlist=[]
for line in ifile:
    SRRlist.append(line.replace("\n",""))

for SRRacc in SRRlist:
    cmd= "~/RNA_ALS/Software/sratoolkit.3.2.1-ubuntu64/bin/fastq-dump --outdir fastq --skip-technical --split-files -A "+SRRacc+" --gzip"
    print(cmd)
    os.system(cmd)
