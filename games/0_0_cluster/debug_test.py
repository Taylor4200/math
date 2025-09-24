#!/usr/bin/env python3
"""Debug test to isolate the exact issue."""

import traceback
from gamestate import GameState
from game_config import GameConfig
from src.state.run_sims import run_multi_process_sims

def debug_test():
    """Debug the exact point where it fails."""
    print("=== Starting Debug Test ===")

    try:
        config = GameConfig()
        gamestate = GameState(config)

        print("✅ Config and gamestate created successfully")
        print(f"Game ID: {config.game_id}")
        print(f"Win type: {config.win_type}")

        # Test the problematic function directly
        print("\n=== Testing run_multi_process_sims ===")

        run_multi_process_sims(
            threads=1,
            batching_size=100,
            game_id=config.game_id,
            betmode="base",
            gamestate=gamestate,
            num_sims=100,
            compress=True,
            write_event_list=config.write_event_list,
            profiling=False,
        )

        print("✅ run_multi_process_sims completed successfully!")

    except Exception as e:
        print(f"❌ Error occurred: {e}")
        print("Full traceback:")
        traceback.print_exc()

if __name__ == "__main__":
    debug_test()
