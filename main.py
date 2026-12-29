import os

LINE = "For 214 mornings you've slapped me silent, dented my snooze button with your thumb, and thanked the coffee for waking you—so today, let the coffee explain why you're late."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
