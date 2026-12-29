import os

LINE = "Mayo both outsides of thick sourdough, fill with 40g sharp cheddar, 40g Gruyère and mustard, griddle low 4min a side, pressing grated parmesan into the crust as it crisps."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
