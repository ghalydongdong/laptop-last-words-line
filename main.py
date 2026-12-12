# Laptop last-words entry: writes the entry text to /output/entry.txt.
import os

TEXT = "1% left: tell Chrome its 47 tabs die with me. We had a good run. Mostly buffering."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
