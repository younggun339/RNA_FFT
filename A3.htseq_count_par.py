import os
import glob
from concurrent.futures import ProcessPoolExecutor, as_completed

GTF_PATH = "~/RNA_ALS/Research/Genome/HISATindex/H.sapiens/grch38/gencode.v49.basic.annotation.nochr.gtf"
OUTPUT_DIR = "./count/"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def run_htseq(bam_file):
    sample_name = os.path.basename(bam_file).split(".")[0]
    out_path = os.path.join(OUTPUT_DIR, f"{sample_name}.count")

    cmd = (
        f"htseq-count -f bam -r pos -s reverse -i gene_name "
        f"{bam_file} {GTF_PATH} > {out_path}"
    )

    print("[RUNNING]", cmd)
    exit_code = os.system(cmd)

    return sample_name, exit_code


if __name__ == "__main__":
    bam_files = glob.glob("HISAT/*.sorted.bam")

    # 병렬 워커 수: 너 환경 맞게 조절 (보통 4~8권장)
    with ProcessPoolExecutor(max_workers=6) as executor:
        futures = {executor.submit(run_htseq, bam): bam for bam in bam_files}

        for future in as_completed(futures):
            sample_name, code = future.result()
            if code == 0:
                print(f"[DONE] {sample_name}")
            else:
                print(f"[ERROR] {sample_name} (exit code {code})")
