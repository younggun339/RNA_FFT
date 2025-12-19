import os, glob

file_list = glob.glob("HISAT/*.count")
file_list.sort()
ofile = open("gene.count.header","w")
ofile.write("gene_name")
for i in range(len(file_list)):
    sample_name=file_list[i].split("/")[-1].split("_")[0]
    ofile.write("\t"+sample_name)
ofile.write("\n")
ofile.close()
cmd = "paste"
for i in range(len(file_list)):
    cmd = cmd+" "+file_list[i]
cmd = cmd+" | cut -f 1"
for i in range(len(file_list)):
    cmd = cmd+","+str((i+1)*2)
cmd = cmd+" > gene.count.data"
print(cmd)
os.system(cmd)

cmd = "cat gene.count.header gene.count.data > gene.count"
print(cmd)
os.system(cmd)
cmd = "rm gene.count.header gene.count.data"
print(cmd)
os.system(cmd)