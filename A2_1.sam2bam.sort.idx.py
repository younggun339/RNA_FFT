import os, glob

file_list = glob.glob("HISAT/*.sam")

for i in range(len(file_list)):
    sample_name=file_list[i].split(".")[0]
    cmd = "samtools view -b -o "+sample_name+".bam "+file_list[i]
    print(cmd)
    os.system(cmd)
    cmd = "samtools sort -o "+sample_name+".sorted.bam "+sample_name+".bam"
    print(cmd)
    os.system(cmd)
    cmd = "samtools index "+sample_name+".sorted.bam "+sample_name+".sorted.bam.bai"
    print(cmd)
    os.system(cmd)