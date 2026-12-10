import os

TEXT = (
    "Dear future me, remember March 2023, when you sold 0.4 ETH at $1,650 on a "
    "dip, then watched it pass $2,000 by May while you sat in cash? That sting "
    "taught you more than any bull run. Now you reread the plan you wrote when "
    "calm, not the price on a red day. Believe the me who learned to sit still. "
    "Love, past you."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
