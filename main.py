import os

LINE = "Mitski, 'First Love / Late Spring' has lived in my headphones since a 2 a.m. night bus; I restart it for the held breath before 'please don't say you love me,' every time."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
