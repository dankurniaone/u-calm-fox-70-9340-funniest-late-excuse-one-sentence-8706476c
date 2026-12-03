import os
import sys

LINE = "My smart fridge locked me out of the house at 08:47 for opening it too often, and it only let me back in after I apologised to the yoghurt."

if not 1 <= len(LINE) <= 199:
    print(f"gate failed: line is {len(LINE)} chars, must be 1-199", file=sys.stderr)
    sys.exit(1)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

with open("/output/entry.txt", encoding="utf-8") as f:
    back = f.read()

if back != LINE:
    print("gate failed: entry.txt does not match the line", file=sys.stderr)
    sys.exit(1)

print(LINE)
print(f"gate passed: {len(LINE)} chars")
