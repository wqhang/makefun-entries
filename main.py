import os

LINE = "Eight months forgotten in the closet, then horizontal rain and a puddle sprint: I did not break, I resigned, and the wind signed the paperwork."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
