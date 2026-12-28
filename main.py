import os
os.makedirs("/output", exist_ok=True)
line = "It's 2 a.m. and you're opening me for the fifth time hoping new food has spawned; the only thing that's changed is the milk, and it has chosen violence."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
