import os, shutil, glob

src_dir = "fastq"
dst_dir = "FASTQ"
exclude = ["SRR24843592_1.fastq.gz", "SRR24843592_2.fastq.gz"]  # 제외할 2개 파일명

os.makedirs(dst_dir, exist_ok=True)

for file in glob.glob(os.path.join(src_dir, "*.fastq.gz")):
    base = os.path.basename(file)
    if base in exclude:
        print(f"⏭️ 제외: {base}")
        continue

    dst = os.path.join(dst_dir, base)
    print(f"🚚 이동: {base}")
    shutil.move(file, dst)
