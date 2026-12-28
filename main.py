import os
os.makedirs("/output", exist_ok=True)
line = "I changed it at 3 a.m. after a security alert, wrote it on a sticky note, then threw the note away with the takeaway menu."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
