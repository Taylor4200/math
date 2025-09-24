import time
from game_override import GameStateOverride
from src.calculations.lines import Lines


class GameState(GameStateOverride):
    """Handles game logic and events for a single simulation number/game-round."""

    def run_spin(self, sim):
        self.reset_seed(sim)
        self.repeat = True
        start_time = time.time()
        
        while self.repeat:
            # Time-based protection (120 seconds max per spin) - EXCEPT for max wins
            if time.time() - start_time > 120 and self.criteria != "wincap":
                print(f"WARNING: Thread taking too long (>120s), breaking out")
                break
            self.reset_book()
            self.draw_board(emit_event=True)  # Explicitly enable event emission

            # Evaluate wins, update wallet, transmit events
            self.evaluate_lines_board()

            self.win_manager.update_gametype_wins(self.gametype)
            if self.check_fs_condition():
                self.run_freespin_from_base()

            self.evaluate_finalwin()
            self.check_repeat()

        self.imprint_wins()

    def run_freespin(self):
        self.reset_fs_spin()
        MAX_FREE_SPINS = 40  # Prevent infinite free spin loops
        original_tot_fs = self.tot_fs
        
        while self.fs < self.tot_fs:
            # Prevent infinite free spin loops
            if self.tot_fs > original_tot_fs + MAX_FREE_SPINS:
                # Force a max win by filling board with wilds and high multipliers
                self.force_max_win()
                break
                
            self.update_freespin()
            self.draw_board(emit_event=True)  # Explicitly enable event emission

            self.evaluate_lines_board()

            if self.check_fs_condition():
                self.update_fs_retrigger_amt()

            self.win_manager.update_gametype_wins(self.gametype)

        self.end_freespin()

    def force_max_win(self):
        """Force a max win when hitting free spin cap to prevent infinite loops."""
        # Fill board with highest paying symbols and apply max multipliers
        for reel in range(len(self.board)):
            for row in range(len(self.board[reel])):
                # Set to highest paying symbol (usually wild or scatter)
                self.board[reel][row] = self.get_highest_paying_symbol()
        
        # Apply maximum multipliers
        self.win_manager.spin_win = self.config.wincap
        self.win_manager.running_bet_win = self.config.wincap
        self.final_win = self.config.wincap
