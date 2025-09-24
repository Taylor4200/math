#!/usr/bin/env python3
"""Test RTP calculation with corrected cascading multiplier logic."""

from gamestate import GameState
from game_config import GameConfig

def rtp_test():
    """Test RTP with 50 simulations to see if values are reasonable."""
    print("=== RTP Test (Fixed Cascading Multiplier) ===")

    config = GameConfig()
    gamestate = GameState(config)

    # Set required attributes
    gamestate.betmode = "base"
    gamestate.criteria = "basegame"
    gamestate.gametype = "basegame"

    num_sims = 50
    sim_to_criteria = {i: "basegame" for i in range(num_sims)}

    print(f"Running {num_sims} simulations...")
    print("Expected RTP: ~96%")
    print("Expected base game RTP: ~55% of total")
    print("Expected free game RTP: ~45% of total")
    print()

    # Run simulation
    gamestate.run_sims(
        betmode_copy_list=[config],
        betmode="base",
        sim_to_criteria=sim_to_criteria,
        total_threads=1,
        total_repeats=1,
        num_sims=num_sims,
        thread_index=0,
        repeat_count=0,
        compress=True,
        write_event_list=False,
    )

    print("\n" + "="*50)
    print("RTP RESULTS:")
    print("If you see values around 96%, the fix worked!")
    print("If you still see 1500%+, there's still an issue.")

if __name__ == "__main__":
    rtp_test()




