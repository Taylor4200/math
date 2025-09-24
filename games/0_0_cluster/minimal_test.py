#!/usr/bin/env python3
"""Minimal test that should work."""

import traceback
from gamestate import GameState
from game_config import GameConfig

def minimal_test():
    """Test the most basic functionality."""
    print("=== Minimal Test ===")

    try:
        # Create config and gamestate
        config = GameConfig()
        gamestate = GameState(config)

        print("✅ Config and gamestate created")

        # Set required attributes
        gamestate.betmode = "base"
        gamestate.criteria = "basegame"
        gamestate.gametype = "basegame"

        print("✅ Attributes set")

        # Test a few spins
        print("\n=== Testing Spins ===")
        for i in range(10):
            gamestate.run_spin(i)
            print(f"Spin {i}: win={gamestate.final_win}")

        print("✅ All spins completed successfully!")
        return True

    except Exception as e:
        print(f"❌ Error: {e}")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = minimal_test()
    print(f"\nTest result: {'PASS' if success else 'FAIL'}")




