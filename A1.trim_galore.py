import os, glob, time

file_list = glob.glob("fastq/*")

for i in range(len(file_list)):
    cmd = "trim_galore --fastqc -o trim_galore "+file_list[i]
    print(cmd)
    os.system(cmd)