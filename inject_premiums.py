import os
import random

# Config
path = "games/0_0_lines/reels/BR0.csv"
inject_ratio = 0.15  # 5% of symbols will be replaced with H1/H2/H3
premium_weights = [0.5, 0.3, 0.2]  # H1 > H2 > H3

# Premium symbol picker
def random_premium():
    return random.choices(["H1", "H2", "H3"], weights=premium_weights, k=1)[0]

def inject_premiums(lines):
    updated_lines = []
    for line in lines:
        symbols = line.strip().split(",")
        for i in range(len(symbols)):
            if symbols[i] in ["L1", "L2", "L3", "L4"]:
                if random.random() < inject_ratio:
                    symbols[i] = random_premium()
        updated_lines.append(",".join(symbols) + "\n")
    return updated_lines

# Check file
if not os.path.exists(path):
    print(f"❌ File not found: {path}")
else:
    with open(path, "r") as f:
        lines = f.readlines()

    updated = inject_premiums(lines)

    with open(path, "w") as f:
        f.writelines(updated)

    print(f"✅ Injected H1/H2/H3 into {path} (approx. {inject_ratio*100:.1f}% of symbols)")
