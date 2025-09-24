"""Cluster game configuration file/setup"""

import os
import sys
import os

# Add the correct src path to sys.path
current_dir = os.path.dirname(__file__)  # games/0_0_cluster
project_root = os.path.abspath(os.path.join(current_dir, '..', '..'))  # math-sdk-2
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)

from config.config import Config
from src.config.distributions import Distribution
from src.config.betmode import BetMode


class GameConfig(Config):
    """Singleton cluster game configuration class."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        super().__init__()
        self.game_id = "0_0_cluster"
        self.provider_number = 0
        self.working_name = "Sample Cluster Game"
        self.wincap = 10000.0
        self.win_type = "cluster"
        self.rtp = 0.9600
        self.construct_paths()

        # Game Dimensions
        self.num_reels = 6
        # Optionally include variable number of rows per reel
        self.num_rows = [5] * self.num_reels
        # Board and Symbol Properties
        t1, t2, t3, t4 = (4, 4), (5, 6), (7, 9), (10, 25)
        pay_group = {
            # High value symbols - SCALED DOWN for 96% RTP
            (t1, "H1"): 0.005,
            (t2, "H1"): 0.0125,
            (t3, "H1"): 0.025,
            (t4, "H1"): 0.06,
            (t1, "H2"): 0.002,
            (t2, "H2"): 0.005,
            (t3, "H2"): 0.01,
            (t4, "H2"): 0.04,
            (t1, "H3"): 0.0013,
            (t2, "H3"): 0.0032,
            (t3, "H3"): 0.007,
            (t4, "H3"): 0.03,
            (t1, "H4"): 0.001,
            (t2, "H4"): 0.0025,
            (t3, "H4"): 0.006,
            (t4, "H4"): 0.02,
            # Low value symbols (already in correct range)
            (t1, "L1"): 0.006,
            (t2, "L1"): 0.015,
            (t3, "L1"): 0.04,
            (t4, "L1"): 0.1,
            (t1, "L2"): 0.004,
            (t2, "L2"): 0.012,
            (t3, "L2"): 0.035,
            (t4, "L2"): 0.08,
            (t1, "L3"): 0.002,
            (t2, "L3"): 0.008,
            (t3, "L3"): 0.025,
            (t4, "L3"): 0.05,
            (t1, "L4"): 0.001,
            (t2, "L4"): 0.005,
            (t3, "L4"): 0.015,
            (t4, "L4"): 0.04,
            (t1, "L5"): 0.0005,
            (t2, "L5"): 0.0025,
            (t3, "L5"): 0.01,
            (t4, "L5"): 0.03,
            # Bonus symbol
            (t1, "B"): 0.0,  # Bonus symbol doesn't pay directly
            (t2, "B"): 0.0,
            (t3, "B"): 0.0,
            (t4, "B"): 0.0,
            # Padding symbol
            (t1, "S"): 0.0,  # Padding symbol doesn't pay
            (t2, "S"): 0.0,
            (t3, "S"): 0.0,
            (t4, "S"): 0.0,
        }
        self.paytable = self.convert_range_table(pay_group)

        self.include_padding = True
        self.special_symbols = {"scatter": ["B"]}

        self.freespin_triggers = {
            self.basegame_type: {3: 6, 4: 8, 5: 10},
            self.freegame_type: {3: 6, 4: 8, 5: 10},
        }
        self.anticipation_triggers = {
            self.basegame_type: 2,  # Trigger anticipation at 2 scatters (one less than minimum 3)
            self.freegame_type: 2,
        }

        self.maximum_board_mult = 1024

        reels = {"BR0": "BR0.csv", "FR0": "FR0.csv", "WCAP": "WCAP.csv"}
        self.reels = {}
        for r, f in reels.items():
            self.reels[r] = self.read_reels_csv(
                os.path.join(self.reels_path, f))

        self.bet_modes = [
            BetMode(
                name="base",
                cost=1.0,
                rtp=self.rtp,
                max_win=self.wincap,
                auto_close_disabled=False,
                is_feature=True,
                is_buybonus=False,
                distributions=[
                    Distribution(
                        criteria="wincap",
                        quota=0.000004,  # 1 in 250,000 - extremely rare natural hit
                        win_criteria=self.wincap,
                        conditions={
                            "reel_weights": {
                                self.basegame_type: {"BR0": 1},
                                self.freegame_type: {"FR0": 1, "WCAP": 5},
                            },
                            "mult_values": {
                                self.basegame_type: {1: 1},
                                self.freegame_type: {2: 0.01, 3: 0.005, 4: 0.003, 5: 0.001, 10: 0.0005, 20: 0.0002, 50: 0.0001},
                            },
                            "scatter_triggers": {4: 1, 5: 2},
                            "force_wincap": True,
                            "force_freegame": True,
                        },
                    ),
                    Distribution(
                        criteria="freegame",
                        quota=0.003,  # Much rarer - 1 in ~333 spins for proper RTP split
                        conditions={
                            "reel_weights": {
                                self.basegame_type: {"BR0": 1},
                                self.freegame_type: {"FR0": 1},
                            },
                            "scatter_triggers": {3: 1},  # 1 in 333 spins
                            "mult_values": {
                                self.basegame_type: {1: 1},
                                self.freegame_type: {
                                    2: 0.01,   # Much lower for proper RTP
                                    3: 0.005,  # Much lower for proper RTP
                                    5: 0.001,  # Much lower for proper RTP
                                    10: 0.0005, # Much lower for proper RTP
                                    20: 0.0002, # Much lower for proper RTP
                                    50: 0.0001, # Much lower for proper RTP
                                    100: 0.00005, # Much lower for proper RTP
                                },
                            },
                            "force_wincap": False,
                            "force_freegame": True,
                        },
                    ),
                    Distribution(
                        criteria="0",
                        quota=0.597,  # No wins - reduced to balance quotas
                        win_criteria=0.0,
                        conditions={
                            "reel_weights": {
                                self.basegame_type: {"BR0": 1},
                                self.freegame_type: {"FR0": 1},
                            },
                            "mult_values": {
                                self.basegame_type: {1: 1},
                            },
                            "force_wincap": False,
                            "force_freegame": False,
                        },
                    ),
                    Distribution(
                        criteria="basegame",
                        quota=0.40,  # Base game wins - increased for proper RTP split
                        conditions={
                            "reel_weights": {
                                self.basegame_type: {"BR0": 1},
                                self.freegame_type: {"FR0": 1},
                            },
                            "force_wincap": False,
                            "force_freegame": False,
                        },
                    ),
                ],
            ),
            BetMode(
                name="bonus",
                cost=200,
                rtp=0.953,  # 95.3% RTP for bonus buys (increased volatility)
                max_win=self.wincap,
                auto_close_disabled=False,
                is_feature=True,
                is_buybonus=False,
                distributions=[
                    Distribution(
                        criteria="wincap",
                        quota=0.000026,  # 1 in 35,000 - high risk/reward buy for 200x
                        win_criteria=self.wincap,
                        conditions={
                            "reel_weights": {
                                self.basegame_type: {"BR0": 1},
                                self.freegame_type: {"FR0": 1, "WCAP": 5},
                            },
                            "mult_values": {
                                self.basegame_type: {1: 1},
                                self.freegame_type: {
                                    5: 70,    # Minimum 5x (common)
                                    10: 20,   # Common
                                    20: 7,    # Uncommon
                                    50: 1.5,    # Rare
                                    100: 1,   # Very rare
                                },
                            },
                            "scatter_triggers": {4: 1, 5: 2},
                            "force_wincap": True,
                            "force_freegame": True,
                        },
                    ),
                    Distribution(
                        criteria="freegame",
                        quota=0.999,  # Direct bonus purchase
                        conditions={
                            "reel_weights": {
                                self.basegame_type: {"BR0": 1},
                                self.freegame_type: {"FR0": 1},
                            },
                            "scatter_triggers": {3: 20, 4: 10, 5: 2},
                            "mult_values": {
                                self.basegame_type: {1: 1},
                                self.freegame_type: {
                                    2: 10,    # Much more frequent - this is a BONUS!
                                    3: 8,     # Much more frequent
                                    5: 6,     # Min 5x more frequent
                                    10: 4,    # Higher multipliers more frequent
                                    20: 3,    # Higher multipliers more frequent  
                                    50: 2.3,  # Still rare but possible
                                    100: 1.7, # Ultra rare but exciting
                                },
                            },
                            "force_wincap": False,
                            "force_freegame": True,
                        },
                    ),
                ],
            ),
        ]

        # Optimisation(rtp, avgWin, hit-rate, recordConditions)
