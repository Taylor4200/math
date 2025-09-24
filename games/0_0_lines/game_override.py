from game_executables import GameExecutables
from src.calculations.statistics import get_random_outcome


class GameStateOverride(GameExecutables):
    """
    This class is is used to override or extend universal state.py functions.
    e.g: A specific game may have custom book properties to reset
    """

    def reset_book(self):
        super().reset_book()
        # Initialize chest selection for bonus modes
        self.chest_selection = None
        self.chest_multiplier = 1

    def assign_special_sym_function(self):
        self.special_symbol_functions = {
            "W": [self.assign_mult_property],
        }

    def assign_mult_property(self, symbol) -> dict:
        """Assign multiplier value to Wild symbol based on bet mode."""
        multiplier_value = 1
        
        # Apply wild multipliers in both base games and free games
        if self.gametype == self.config.freegame_type:
            # Get current bet mode name
            current_betmode = self.get_current_betmode().get_name()
            
            # Blood Eclipse mode has enhanced wild multipliers (minimum 5x)
            if current_betmode == "blood_eclipse":
                multiplier_value = get_random_outcome(
                    self.get_current_distribution_conditions()["mult_values"][self.gametype]
                )
            else:
                # Standard wild multipliers for other modes (2x-100x)
                multiplier_value = get_random_outcome(
                    self.get_current_distribution_conditions()["mult_values"][self.gametype]
                )
        else:
            # In base game, wild symbols can have multipliers too (but rarer)
            multiplier_value = get_random_outcome(
                self.get_current_distribution_conditions()["mult_values"][self.gametype]
            )
                
        symbol.assign_attribute({"multiplier": multiplier_value})

    def run_freespin(self):
        """Run free spins without any chest selection mechanic."""
        super().run_freespin()

    def check_repeat(self):
        super().check_repeat()
        if self.repeat is False:
            win_criteria = self.get_current_betmode_distributions().get_win_criteria()
            if win_criteria is not None and self.final_win != win_criteria:
                self.repeat = True
                return
            if win_criteria is None and self.final_win == 0:
                self.repeat = True
                return
