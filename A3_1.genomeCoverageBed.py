import os, glob

file_list = glob.glob("HISAT/*.sorted.bam")

for i in range(len(file_list)):
    sample_name=file_list[i].split(".")[0]
    cmd = "samtools view -F 256 "+sample_name+".sorted.bam | wc -l"
    stdout = os.popen(cmd)
    scaleFactor=1000000/int(stdout.readline())
    
    cmd = "genomeCoverageBed -split -ibam "+sample_name+".sorted.bam "
    cmd = cmd+" -bg -scale "+str(scaleFactor)+" > "+sample_name+".bedgraph"
    print(cmd)
    os.system(cmd)