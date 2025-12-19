import os, glob

file_list = glob.glob("trim_galore/*.fq.gz")

for i in range(len(file_list)):
    cmd = "~/RNA_ALS/Software/hisat2-2.2.1/hisat2 -x ~/RNA_ALS/Research/Genome/HISATindex/H.sapiens/grcm38/genome -U "+file_list[i]+" -S HISAT/"+file_list[i].split("/")[-1].split(".")[0]+".sam"
    print(cmd)
    os.system(cmd)