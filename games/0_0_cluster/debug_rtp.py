#!/usr/bin/env python3
"""Debug RTP mismatch issue"""

import sys
import os

# Add the correct path for imports
# Add the correct src path to sys.path
current_dir = os.path.dirname(__file__)  # games/0_0_cluster
project_root = os.path.abspath(os.path.join(current_dir, '..', '..'))  # math-sdk-2
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)
from config.config import Config
from config.distributions import Distribution
from config.betmode import BetMode

class DebugGameConfig(Config):
    """Debug version of game config"""

    def __init__(self):
        super().__init__()
        self.game_id = "0_0_cluster"
        self.provider_number = 0
        self.working_name = "Sample Cluster Game"
        self.wincap = 12500.0
        self.win_type = "cluster"
        self.rtp = 0.9600

        # Create betmodes to test
        self.bet_modes = [
            BetMode(
                name="base",
                cost=1.0,
                rtp=self.rtp,
                max_win=self.wincap,
                auto_close_disabled=False,
                is_feature=True,
                is_buybonus=False,
                distributions=[],
            ),
            BetMode(
                name="bonus",
                cost=200,
                rtp=0.953,
                max_win=self.wincap,
                auto_close_disabled=False,
                is_feature=True,
                is_buybonus=False,
                distributions=[],
            ),
        ]

if __name__ == "__main__":
    config = DebugGameConfig()

    for i, betmode in enumerate(config.bet_modes):
        print(f"Betmode {i}:")
        print(f"RTP: {betmode.get_rtp()}")
        print()

    # Test optimization RTP calculation
    base_opt_rtp = 0.0 + 0.0 + 0.37 + 0.59  # wincap + 0 + freegame + basegame
    bonus_opt_rtp = 0.953  # freegame only

    print(f"Base optimization RTP: {base_opt_rtp}")
    print(f"Bonus optimization RTP: {bonus_opt_rtp}")

    print(f"\nBase betmode RTP: {config.bet_modes[0].get_rtp()}")
    print(f"Bonus betmode RTP: {config.bet_modes[1].get_rtp()}")

    print(f"\nBase RTP match: {abs(config.bet_modes[0].get_rtp() - base_opt_rtp) < 0.00001}")
    print(f"Bonus RTP match: {abs(config.bet_modes[1].get_rtp() - bonus_opt_rtp) < 0.00001}")
