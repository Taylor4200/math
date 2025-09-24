#!/usr/bin/env python3
"""Simple working run script that creates books."""

from gamestate import GameState
from game_config import GameConfig

def simple_run():
    """Run a simple simulation that works."""
    print("=== Simple Cluster Game Book Creation ===")

    # Create config and gamestate
    config = GameConfig()
    gamestate = GameState(config)

    print("✅ Config and gamestate created")
    print(f"Game: {config.game_id}")
    print(f"Dimensions: {config.num_reels} reels x {config.num_rows} rows")
    print(f"Win type: {config.win_type}")
    print(f"Max win: {config.wincap}x")
    print(f"RTP: {config.rtp}")

    # Set up for base mode
    gamestate.betmode = "base"
    num_sims = 1000  # 1k simulations for testing
    sim_to_criteria = {i: "basegame" for i in range(num_sims)}

    print(f"\nRunning {num_sims} simulations for base mode...")

    # Run the simulation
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

    print("✅ Simulation completed successfully!")
    print(f"Library entries: {len(gamestate.library)}")
    print(f"RTP results: Check the temp files in library/temp_multi_threaded_files/")

    # Check if files were created
    import os
    temp_dir = "library/temp_multi_threaded_files"
    if os.path.exists(temp_dir):
        files = os.listdir(temp_dir)
        if files:
            print(f"✅ Created {len(files)} temp files:")
            for file in files[:5]:  # Show first 5 files
                print(f"  - {file}")
        else:
            print("❌ No temp files created")
    else:
        print("❌ Temp directory not found")

if __name__ == "__main__":
    simple_run()
