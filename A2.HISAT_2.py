import os, glob
from concurrent.futures import ProcessPoolExecutor

file_list = glob.glob("trim_galore/*_1_val_1.fq.gz")

def run_cmd(file_path):
    base = file_path.split("/")[-1].split("_1_val_1.fq.gz")[0]
    r1 = file_path
    r2 = file_path.replace("_1_val_1.fq.gz", "_2_val_2.fq.gz")

    output_sam = f"HISAT/{base}.sam"

    cmd = (
        "~/RNA_ALS/Software/hisat2-2.2.1/hisat2 "
        "-x ~/RNA_ALS/Research/Genome/HISATindex/H.sapiens/grch38/genome "
        f"-1 {r1} -2 {r2} "
        f"-S {output_sam} "
        "-p 4"
    )
    print(f"[RUNNING] {cmd}")
    os.system(cmd)
    print(f"[DONE] {base}")

max_workers = 10

with ProcessPoolExecutor(max_workers=max_workers) as executor:
    executor.map(run_cmd, file_list)
