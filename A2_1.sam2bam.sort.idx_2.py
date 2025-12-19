import os
import glob
from concurrent.futures import ProcessPoolExecutor, as_completed

def process_single_file(sam_file):
    sample_name = sam_file.split(".")[0]
    
    # 1) sam → bam
    cmd1 = f"samtools view -b -o {sample_name}.bam {sam_file}"
    os.system(cmd1)

    # 2) sort
    cmd2 = f"samtools sort -o {sample_name}.sorted.bam {sample_name}.bam"
    os.system(cmd2)

    # 3) index
    cmd3 = f"samtools index {sample_name}.sorted.bam {sample_name}.sorted.bam.bai"
    os.system(cmd3)

    return sample_name  # 완료 표시

if __name__ == "__main__":
    sam_files = glob.glob("HISAT/*.sam")

    # 병렬 워커 수: CPU 6~8개 정도 권장
    # (samtools 자체가 multithread 아님 → 과하게 늘리면 I/O 병목 생김)
    with ProcessPoolExecutor(max_workers=8) as executor:
        futures = {executor.submit(process_single_file, f): f for f in sam_files}

        for future in as_completed(futures):
            print("완료:", future.result())
