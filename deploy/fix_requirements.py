"""Siapkan requirements.txt untuk build Docker.

1. File asli bersandi UTF-16 (hasil `pip freeze > requirements.txt` di PowerShell); diubah ke UTF-8.
2. tensorflow diganti tensorflow-cpu dengan versi yang sama (VPS tidak punya GPU, ukuran lebih kecil).
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
raw = open(src, "rb").read()
if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
    text = raw.decode("utf-16")
else:
    text = raw.decode("utf-8-sig")

out = []
for line in text.splitlines():
    line = line.strip()
    if not line:
        continue
    if line.lower().startswith("tensorflow=="):
        line = "tensorflow-cpu==" + line.split("==", 1)[1]
    out.append(line)

with open(dst, "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print(f"{len(out)} paket ditulis ke {dst}")
