import os

LINE = "Monday swapped my alarm for a dream about being early, so I woke up proud, punctual in my sleep, and forty minutes late in real life."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
