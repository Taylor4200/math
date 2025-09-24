"""Game-specific configuration file, inherits from src/config/config.py"""

import os
from src.config.config import Config
from src.config.distributions import Distribution
from src.config.betmode import BetMode


class GameConfig(Config):

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        super().__init__()
        self.game_id = "0_0_lines"  # "0_0_lines"
        self.provider_number = 0
        self.working_name = "Lines - A Slot Game"
        self.wincap = 10000.0  # Maximum win: 10,000x base bet
        self.win_type = "lines"
        self.rtp = 0.952  # Total RTP: 96% (60% base + 36% free spins)
        # Call construct_paths with game_id if the method expects it
        try:
            self.construct_paths(self.game_id)
        except TypeError:
            # If the method doesn't take arguments, call it without
            self.construct_paths()

        # Game Dimensions
        self.num_reels = 5
        self.num_rows = [3] * self.num_reels
        # Board and Symbol Properties
        self.paytable = {
            # Wild Symbol (W) - Only pays on full line (5 of a kind): 50x bet
            # Enables max win math: 20 lines × 50x = 1,000x, with 10x multiplier = 10,000x max win
            (5, "W"): 5000,
            # Premium Symbols
            # 2nd Premium (H2): 5x, 2x, 0.8x
            (5, "H1"): 500,
            (4, "H1"): 200,
            (3, "H1"): 80,
            # 3rd Premium (H3): 4x, 1.8x, 0.7x
            (5, "H2"): 400,
            (4, "H2"): 180,
            (3, "H2"): 70,
            # 4th Premium (H4): 3x, 1.5x, 0.6x
            (5, "H3"): 300,
            (4, "H3"): 150,
            (3, "H3"): 60,
            # Low Symbols - A, K, Q, J: 1.5-2x, 1.2-1.5x, 0.5-0.8x
            (5, "L1"): 200,
            (4, "L1"): 150,
            (3, "L1"): 80,
            (5, "L2"): 180,
            (4, "L2"): 130,
            (3, "L2"): 70,
            (5, "L3"): 180,
            (4, "L3"): 130,
            (3, "L3"): 70,
            (5, "L4"): 150,
            (4, "L4"): 120,
            (3, "L4"): 60,
        }

        self.paylines = {
            1: [
                0,
                0,
                0,
                0,
                0,
            ],
            2: [
                1,
                1,
                1,
                1,
                1,
            ],
            3: [
                2,
                2,
                2,
                2,
                2,
            ],
            4: [
                0,
                1,
                2,
                1,
                0,
            ],
            5: [
                2,
                1,
                0,
                1,
                2,
            ],
            6: [
                0,
                0,
                1,
                2,
                2,
            ],
            7: [
                2,
                2,
                1,
                0,
                0,
            ],
            8: [
                1,
                0,
                1,
                2,
                1,
            ],
            9: [
                1,
                2,
                1,
                0,
                1,
            ],
            10: [
                0,
                1,
                1,
                1,
                2,
            ],
            11: [
                2,
                1,
                1,
                1,
                0,
            ],
            12: [
                0,
                1,
                0,
                1,
                2,
            ],
            13: [
                2,
                1,
                2,
                1,
                0,
            ],
            14: [
                1,
                1,
                0,
                1,
                1,
            ],
            15: [
                1,
                1,
                2,
                1,
                1,
            ],
            16: [
                0,
                2,
                1,
                0,
                2,
            ],
            17: [
                2,
                0,
                1,
                2,
                0,
            ],
            18: [
                0,
                0,
                2,
                0,
                0,
            ],
            19: [
                2,
                2,
                0,
                2,
                2,
            ],
            20: [
                1,
                0,
                0,
                0,
                1,
            ],
        }

        self.include_padding = True
        self.special_symbols = {"wild": ["W"],
                                "scatter": ["S"], "multiplier": ["W"]}

        self.freespin_triggers = {
            self.basegame_type: {3: 6, 4: 8, 5: 10},  # Shadow Spins
            self.freegame_type: {3: 6, 4: 8, 5: 10},  # Shadow Spins retrigger
        }
        self.anticipation_triggers = {
            self.basegame_type: min(self.freespin_triggers[self.basegame_type].keys()) - 1,
            self.freegame_type: min(self.freespin_triggers[self.freegame_type].keys()) - 1,
        }
        # Reels
        reels = {"BR0": "BR0.csv", "FR0": "FR0.csv", "WCAP": "FRWCAP.csv"}
        self.reels = {}
        for r, f in reels.items():
            # Use absolute path to ensure we load from the correct directory
            reel_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reels", f)
            self.reels[r] = self.read_reels_csv(reel_path)

        self.padding_reels[self.basegame_type] = self.reels["BR0"]
        self.padding_reels[self.freegame_type] = self.reels["FR0"]
        self.padding_symbol_values = {"W": {"multiplier": {
            2: 0.5, 3: 0.3, 4: 0.1, 5: 0.05, 10: 0.02, 20: 0.01, 50: 0.005}}}

        # Contains all game-logic simulation conditions
        self.bet_modes = [
            # 1. Base Game - RTP: 96.2%, Bet Multiplier: 1x base bet
            BetMode(
                name="base",
                cost=1.0,
                rtp=0.952,
                max_win=self.wincap,
                auto_close_disabled=False,
                is_feature=False,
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
                        quota=0.006,  # Increased from 0.006 to 0.015 - 1 in ~67 spins
                        conditions={
                            "reel_weights": {
                                self.basegame_type: {"BR0": 1},
                                self.freegame_type: {"FR0": 1},
                            },
                            "scatter_triggers": {3: 1},  # More frequent - 1 in 67 spins
                            "mult_values": {
                                self.basegame_type: {1: 1},
                                self.freegame_type: {
                                    2: 9,      # Much higher frequencies
                                    3: 8,      # Much higher frequencies
                                    5: 6,       # Much higher frequencies
                                    10: 4,      # Much higher frequencies
                                    20: 3,      # Much higher frequencies
                                    50: 1.6,    # Much higher frequencies
                                    100: 1.1,   # Much higher frequencies
                                },
                            },
                            "force_wincap": False,
                            "force_freegame": True,
                        },
                    ),
                    Distribution(
                        criteria="0",
                        quota=0.65,  # Increased from 0.486 to reduce base game wins
                        win_criteria=0.0,
                        conditions={
                            "reel_weights": {self.basegame_type: {"BR0": 1}},
                            "mult_values": {
                                self.basegame_type: {1: 1},
                            },
                            "force_wincap": False,
                            "force_freegame": False,
                        },
                    ),
                    Distribution(
                        criteria="basegame",
                        quota=0.4,  # Reduced from 0.5 to lower base game RTP
                        conditions={
                            "reel_weights": {self.basegame_type: {"BR0": 1}},
                            "mult_values": {
                                self.basegame_type: {
                                    1: 88,    # Slightly more no multiplier
                                    2: 7,     # Slightly less common
                                    3: 2.5,   # Slightly less common
                                    5: 1.5,   # Slightly less common
                                    10: 0.8,  # Slightly less common
                                    20: 0.15, # Slightly less common
                                    50: 0.04, # Slightly less common
                                    100: 0.01 # Slightly less common
                                }
                            },
                            "force_wincap": False,
                            "force_freegame": False,
                        },
                    ),
                ],
            ),
            # 2. Shadow Spins (Bonus Buy) - RTP: 96.0%, Bet Multiplier: 100x base bet
            BetMode(
                name="bonus",
                cost=100.0,
                rtp=0.947,
                max_win=self.wincap,
                auto_close_disabled=False,
                is_feature=False,
                is_buybonus=True,
                distributions=[
                    Distribution(
                        criteria="wincap",
                        quota=0.000026,  # 1 in 35,000 - high risk/reward buy for 100x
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
