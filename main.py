import os

LINE = "Sorry, but the latch clicked, the hallway was warm, and after a winter squashed in your coat pocket we could not face one more grocery run."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
