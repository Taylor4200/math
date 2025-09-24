#!/usr/bin/env python3
"""Simple test to verify book creation works."""

from gamestate import GameState
from game_config import GameConfig
from src.state.run_sims import create_books

def test_create_books():
    """Test the create_books function with minimal settings."""
    print("Testing create_books function...")

    config = GameConfig()
    gamestate = GameState(config)

    # Minimal test settings
    num_sim_args = {
        "base": 100,  # Just 100 simulations
    }

    batching_size = 50
    num_threads = 1
    compression = True
    profiling = False

    print(f"Running with: {num_sim_args} simulations, {num_threads} threads, batch size {batching_size}")

    try:
        create_books(
            gamestate,
            config,
            num_sim_args,
            batching_size,
            num_threads,
            compression,
            profiling,
        )
        print("✅ create_books completed successfully!")
        return True
    except Exception as e:
        print(f"❌ create_books failed with error: {e}")
        return False

if __name__ == "__main__":
    success = test_create_books()
    if success:
        print("\n🎉 Book creation is working correctly!")
    else:
        print("\n💥 Book creation has issues that need to be fixed.")




