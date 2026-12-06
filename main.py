import os

line = "We delayed again because the final boss still crashes whenever anyone fights him on the office couch TV, which only works if you slap the side twice and say sorry."
assert len(line) <= 200
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
