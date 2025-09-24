import sys
import os
sys.path.append(os.path.join(os.getcwd(), 'games', '0_0_lines'))

from game_config import GameConfig
from game_optimization import OptimizationSetup

config = GameConfig()
print("Bet modes:")
for bm in config.bet_modes:
    print(f"  {bm.get_name()}: {bm.get_rtp()}")

print("\nOptimization setup:")
opt_setup = OptimizationSetup(config)

for mode_name, mode_data in config.opt_params.items():
    print(f"\n{mode_name}:")
    total_rtp = 0
    for condition_name, condition_data in mode_data["conditions"].items():
        rtp = condition_data.get("rtp", 0)
        total_rtp += rtp
        print(f"  {condition_name}: {rtp}")
    print(f"  Total RTP: {total_rtp}") 