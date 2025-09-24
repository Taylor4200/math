#!/usr/bin/env python3
"""Test the RTP fix."""

from gamestate import GameState
from game_config import GameConfig

def test_rtp_fix():
    """Test that the RTP fix works."""
    print("=== TESTING RTP FIX ===")

    config = GameConfig()
    gamestate = GameState(config)

    # Set required attributes
    gamestate.betmode = "base"
    gamestate.criteria = "basegame"
    gamestate.gametype = "basegame"

    # Run a single spin
    print("Running single spin...")
    gamestate.run_spin(0)
    gamestate.evaluate_finalwin()

    print("\nRESULTS:")
    print(f"  Final win: {gamestate.final_win}")
    print(f"  Book base wins: {gamestate.book.basegame_wins}")
    print(f"  Book free wins: {gamestate.book.freegame_wins}")
    print(f"  Book total: {gamestate.book.payout_multiplier}")

    if gamestate.final_win > 0:
        print("✅ RTP FIX WORKS! Final win is properly calculated.")
    else:
        print("❌ RTP FIX FAILED! Final win is still 0.")

if __name__ == "__main__":
    test_rtp_fix()
