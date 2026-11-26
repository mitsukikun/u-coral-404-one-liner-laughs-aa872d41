import os

line = ("I asked my smart speaker for motivation "
        "and it said, 'Have you tried turning yourself off and on again?'")

# keep the entry within the 200-character limit
assert len(line) <= 200

for folder in ("/output", "output"):
    try:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
