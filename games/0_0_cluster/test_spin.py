#!/usr/bin/env python3
"""Simple test to verify spin logic works without threading."""

from gamestate import GameState
from game_config import GameConfig

def test_single_spin():
    """Test a single spin to verify basic functionality."""
    print("Testing single spin...")

    config = GameConfig()
    gamestate = GameState(config)

    # Set required attributes for single spin testing
    gamestate.betmode = "base"
    gamestate.criteria = "basegame"
    gamestate.gametype = "basegame"

    # Test a few spins
    for sim in range(5):
        print(f"\n--- Testing Spin {sim} ---")
        gamestate.run_spin(sim)
        print(f"Spin {sim} completed. Final win: {gamestate.final_win}")

    print("\nSingle spin test completed successfully!")

if __name__ == "__main__":
    test_single_spin()
