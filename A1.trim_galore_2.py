import os, glob
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.makedirs("trim_galore", exist_ok=True)

# fastq 파일들 찾기
files = glob.glob("fastq/*.fastq.gz")

# Pair 자동 생성
pairs = {}
for f in files:
    name = Path(f).name
    base = name.replace("_1.fastq.gz","").replace("_2.fastq.gz","")
    pairs.setdefault(base, []).append(f)

def run_trim_galore(base, r1, r2):
    cmd = (
        f"trim_galore --paired --fastqc --cores 8 "  # cutadapt 8 threads
        f"-o trim_galore {r1} {r2}"
    )
    print(f"[RUNNING] {base}\n{cmd}")
    os.system(cmd)
    print(f"[DONE] {base}")

tasks = []

max_workers = 8  # 병렬 개수 (8~12 스레드 서버면 4~6이 안정적)

with ProcessPoolExecutor(max_workers=max_workers) as executor:
    for base, pair in pairs.items():
        if len(pair) != 2:
            print(f"[SKIP] {base}: pair count != 2")
            continue
        
        r1 = [p for p in pair if "_1" in p][0]
        r2 = [p for p in pair if "_2" in p][0]

        executor.submit(run_trim_galore, base, r1, r2)
