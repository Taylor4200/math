#!/usr/bin/env python3
"""Debug scatter symbol issue"""

import sys
import os

# Add the correct path for imports
# Add the correct src path to sys.path
current_dir = os.path.dirname(__file__)  # games/0_0_cluster
project_root = os.path.abspath(os.path.join(current_dir, '..', '..'))  # math-sdk-2
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)
from config.config import Config

class DebugClusterConfig(Config):
    """Debug version of cluster config"""

    def __init__(self):
        super().__init__()
        self.game_id = "0_0_cluster"
        self.provider_number = 0
        self.working_name = "Sample Cluster Game"
        self.wincap = 12500.0
        self.win_type = "cluster"
        self.rtp = 0.9600

        # Set up special symbols
        self.special_symbols = {"wild": ["W"], "scatter": ["B"]}

        # Set up reels
        reels = {"BR0": "BR0.csv", "FR0": "FR0.csv", "WCAP": "WCAP.csv"}
        self.reels = {}
        for r, f in reels.items():
            self.reels[r] = self.read_reels_csv(
                os.path.join(self.reels_path, f))

if __name__ == "__main__":
    config = DebugClusterConfig()

    print("Special symbols:", config.special_symbols)
    print()

    # Check if B is recognized as scatter
    print("Is 'B' a scatter?", "B" in config.special_symbols.get("scatter", []))
    print("Scatter symbols:", config.special_symbols.get("scatter", []))
    print()

    # Check reel data
    print("Reel BR0 data:")
    for i, reel in enumerate(config.reels["BR0"]):
        b_count = reel.count("B")
        if b_count > 0:
            print(f"  Reel {i}: {b_count} B symbols, length: {len(reel)}")
            print(f"    B positions: {[j for j, sym in enumerate(reel) if sym == 'B']}")

    print()
    print("First few symbols in BR0 reel 0:")
    for i, sym in enumerate(config.reels["BR0"][0][:10]):
        print(f"  Position {i}: '{sym}'")
