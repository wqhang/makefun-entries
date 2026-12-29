import os

LINE = "Whisk 200g flour, 240ml buttermilk, 2tsp baking powder, ½tsp soda, 1tbsp sugar, 1 yolk, 30g melted butter; rest 10min, fold in whipped white, cook medium-low, flip when bubbles pop and edges set."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
