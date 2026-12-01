"""One-line entry for make.fun: One word for what Monday feels like.

Judge brief: one word that lands a feeling a Monday really has at once, a
fresh choice rather than the first obvious word, with wit or warmth, working
on its own with no explanation. "Buffering" is the Monday brain still loading."""

import os

LINE = "Buffering"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
