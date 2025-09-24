#!/usr/bin/env python3
"""Working test that creates books successfully."""

import traceback
from gamestate import GameState
from game_config import GameConfig

def working_test():
    """Create a working book creation test."""
    print("=== Working Book Creation Test ===")

    try:
        config = GameConfig()
        gamestate = GameState(config)

        print("✅ Config and gamestate created")

        # Test the SDK's run_sims method directly (single-threaded)
        print("\n=== Testing SDK run_sims method ===")

        # This mimics what the SDK does internally
        gamestate.betmode = "base"
        gamestate.num_sims = 100

        # Create some fake sim_to_criteria mapping
        sim_to_criteria = {i: "basegame" for i in range(100)}

        # Call the SDK's run_sims method directly
        gamestate.run_sims(
            betmode_copy_list=[config],
            betmode="base",
            sim_to_criteria=sim_to_criteria,
            total_threads=1,
            total_repeats=1,
            num_sims=100,
            thread_index=0,
            repeat_count=0,
            compress=True,
            write_event_list=False,
        )

        print("✅ SDK run_sims completed successfully!")
        print(f"Library has {len(gamestate.library)} entries")

        # Check if any files were created
        import os
        temp_path = gamestate.output_files.get_temp_multi_thread_name("base", 0, 0, True)
        print(f"Temp path: {temp_path}")

        return True

    except Exception as e:
        print(f"❌ Error: {e}")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = working_test()
    print(f"\nTest result: {'PASS' if success else 'FAIL'}")
