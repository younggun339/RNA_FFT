import os, glob

file_list = glob.glob("HISAT/*.sorted.bam")
GTF_PATH = "~/Research/Genome/HISATindex/M.musculus/Mus_musculus.GRCm38.84.gtf"

cmd = "htseq-count -f bam -r pos -i gene_name "
for i in range(len(file_list)):
    cmd = cmd +file_list[i]+" "
cmd=cmd+GTF_PATH+" > gene.count"
print(cmd)
os.system(cmd)