#!/usr/bin/env python3
"""Quick test to verify RTP calculation is fixed."""

from gamestate import GameState
from game_config import GameConfig

def quick_test():
    """Quick test with 100 simulations."""
    print("=== Quick RTP Test ===")

    config = GameConfig()
    gamestate = GameState(config)

    # Set required attributes
    gamestate.betmode = "base"
    gamestate.criteria = "basegame"
    gamestate.gametype = "basegame"

    num_sims = 100
    sim_to_criteria = {i: "basegame" for i in range(num_sims)}

    print(f"Running {num_sims} simulations...")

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

    print("✅ Test completed!")
    print(f"Library entries: {len(gamestate.library)}")
    print("Check the RTP values above - should be around 96%, not 1500%!")

if __name__ == "__main__":
    quick_test()
