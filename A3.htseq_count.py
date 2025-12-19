import os, glob

file_list = glob.glob("HISAT/*.sorted.bam")
GTF_PATH = "~/Research/Genome/HISATindex/M.musculus/Mus_musculus.GRCm38.84.gtf"

for i in range(len(file_list)):
    sample_name=file_list[i].split(".")[0]
    cmd = "htseq-count -f bam -r pos -i gene_name "+sample_name+".sorted.bam "
    cmd = cmd+GTF_PATH+" > "+sample_name+".count"
    print(cmd)
    os.system(cmd)