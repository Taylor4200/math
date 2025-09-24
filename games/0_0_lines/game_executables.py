from game_calculations import GameCalculations
from src.calculations.lines import Lines
import random
from src.events.events import fs_trigger_event


class GameExecutables(GameCalculations):

    def evaluate_lines_board(self):
        """Populate win-data, record wins, transmit events."""
        self.win_data = Lines.get_lines(self.board, self.config, global_multiplier=self.global_multiplier)
        
        # Win amounts are converted in the win manager for consistency
        
        Lines.record_lines_wins(self)
        # Ensure the spin win is also converted to match the win data
        converted_spin_win = self.win_data["totalWin"]  # Already converted in evaluate_lines_board
        self.win_manager.update_spinwin(converted_spin_win)
        Lines.emit_linewin_events(self)

    def update_freespin_amount(self, scatter_key: str = "scatter") -> None:
        """Randomize initial free spins between 6–10 for Shadow Spins on entry.

        Applies to both natural triggers (basegame) and bonus buys.
        """
        # Random initial FS between 6 and 10 inclusive
        self.tot_fs = random.randint(6, 10)

        if self.gametype == self.config.basegame_type:
            basegame_trigger, freegame_trigger = True, False
        else:
            basegame_trigger, freegame_trigger = False, True

        fs_trigger_event(self, basegame_trigger=basegame_trigger, freegame_trigger=freegame_trigger)
