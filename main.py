"""Entry program for "Sell Ice to a Penguin in One Line" (make.fun).

Writes the entry line to /output/entry.txt.
"""
import os

LINE = "This isn't ice, it's a limited-edition iceberg — pre-shrunk by global warming, and your igloo's resale value depends on owning one."

# Guard the competition's limits: one line, under 200 characters.
assert "\n" not in LINE and len(LINE) <= 199, "entry line out of bounds"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
