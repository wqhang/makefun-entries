import os
os.makedirs("/output", exist_ok=True)
line = "Simmer 700ml water with garlic, 1 tbsp miso, 1 tbsp soy and 1 tsp sesame oil 5 min; add 100g fresh noodles boiled 2 min, top with a 6-min egg, spring onion, chilli oil, and lime to wake it up."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
