#!/usr/bin/env python3
"""Debug the exact RTP calculation issue."""

from gamestate import GameState
from game_config import GameConfig

def debug_rtp_issue():
    """Debug what's causing the RTP inflation."""
    print("=== DEBUGGING RTP ISSUE ===")

    config = GameConfig()
    gamestate = GameState(config)

    # Set up single spin to debug
    gamestate.betmode = "base"
    gamestate.criteria = "basegame"
    gamestate.gametype = "basegame"

    print("Before any spins:")
    print(f"  Win manager base: {gamestate.win_manager.basegame_wins}")
    print(f"  Win manager free: {gamestate.win_manager.freegame_wins}")
    print(f"  Win manager total: {gamestate.win_manager.running_bet_win}")
    print(f"  Cascading multiplier: {gamestate.cascading_multiplier}")

    # Run a single spin
    print("\n=== RUNNING SINGLE SPIN ===")
    gamestate.run_spin(0)

    print("\nAfter spin:")
    print(f"  Final win: {gamestate.final_win}")
    print(f"  Win manager spin_win: {gamestate.win_manager.spin_win}")
    print(f"  Win manager base: {gamestate.win_manager.basegame_wins}")
    print(f"  Win manager free: {gamestate.win_manager.freegame_wins}")
    print(f"  Win manager total: {gamestate.win_manager.running_bet_win}")
    print(f"  Cascading multiplier: {gamestate.cascading_multiplier}")

    # Check after update_gametype_wins
    print("\nAfter update_gametype_wins:")
    gamestate.win_manager.update_gametype_wins(gamestate.gametype)
    print(f"  Win manager spin_win: {gamestate.win_manager.spin_win}")
    print(f"  Win manager base: {gamestate.win_manager.basegame_wins}")
    print(f"  Win manager free: {gamestate.win_manager.freegame_wins}")
    print(f"  Win manager total: {gamestate.win_manager.running_bet_win}")

    # Check the win data
    print(f"\nWin data: {len(gamestate.win_data['wins'])} wins")
    for i, win in enumerate(gamestate.win_data['wins']):
        print(f"  Win {i}: {win}")

    # Check what happens in evaluate_finalwin
    print("\n=== CHECKING evaluate_finalwin ===")
    print(f"Before evaluate_finalwin:")
    print(f"  Win manager running_bet_win: {gamestate.win_manager.running_bet_win}")
    print(f"  Win manager basegame_wins: {gamestate.win_manager.basegame_wins}")
    print(f"  Win manager freegame_wins: {gamestate.win_manager.freegame_wins}")

    gamestate.evaluate_finalwin()
    print(f"After evaluate_finalwin:")
    print(f"  Final win: {gamestate.final_win}")
    print(f"  Book base wins: {gamestate.book.basegame_wins}")
    print(f"  Book free wins: {gamestate.book.freegame_wins}")
    print(f"  Book total: {gamestate.book.payout_multiplier}")

    # Check win_manager after evaluate_finalwin
    print(f"  Win manager running_bet_win: {gamestate.win_manager.running_bet_win}")
    print(f"  Win manager basegame_wins: {gamestate.win_manager.basegame_wins}")
    print(f"  Win manager freegame_wins: {gamestate.win_manager.freegame_wins}")

if __name__ == "__main__":
    debug_rtp_issue()
