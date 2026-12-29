import os
import shutil

# The cat definitely, absolutely, never touched the sofa.
# (The stuffing on its whisker is purely circumstantial.)
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.jpg")

os.makedirs("/output", exist_ok=True)
shutil.copyfile(SOURCE, "/output/entry.png")
