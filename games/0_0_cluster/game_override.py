from game_executables import GameExecutables


class GameStateOverride(GameExecutables):
    """Override or extend universal state.py functions."""

    def reset_book(self):
        super().reset_book()
        self.tumble_win = 0
        self.cascading_multiplier = 1

    def reset_fs_spin(self):
        super().reset_fs_spin()
        self.reset_grid_mults()

    def assign_special_sym_function(self):
        pass

    def draw_board(self):
        self.create_board_reelstrips()
        from src.events.events import reveal_event
        reveal_event(self)

    def check_repeat(self) -> None:
        """Check if spin should repeat based on win criteria."""
        try:
            win_criteria = self.get_current_betmode_distributions().get_win_criteria()
            if win_criteria is not None and self.final_win != win_criteria:
                self.repeat = True
                return
        except (AttributeError, TypeError):
            pass

        # If we get here, the spin is valid - exit the repeat loop
        self.repeat = False

    def check_force_keys(self, description) -> None:
        """Override to fix the tuple/string type mismatch in base SDK."""
        try:
            current_mode_force_keys = self.get_current_betmode().get_force_keys()
            for keyValue in description:
                if keyValue[0] not in current_mode_force_keys:
                    # Convert tuple to string before adding
                    force_key_str = str(keyValue[0])
                    self.get_current_betmode().add_force_key(force_key_str)
        except (AttributeError, TypeError) as e:
            # If there's any issue, just continue without crashing
            pass

    def update_final_win(self) -> None:
        """Override to handle cascading multiplier logic properly."""
        # The cascading multiplier is already applied in gamestate.py
        # Use running_bet_win for the total win
        total_win = round(min(self.win_manager.running_bet_win, self.config.wincap), 4)



        # For cascading multiplier games, the entire win belongs to the current game mode
        # Check if we're in free spin mode by checking the criteria or betmode
        if hasattr(self, 'criteria') and self.criteria == 'freegame':
            # We're in free game mode - entire win goes to free games
            base_win = 0
            free_win = total_win
        elif hasattr(self, 'betmode') and self.betmode == 'bonus':
            # We're in bonus mode - entire win goes to free games
            base_win = 0
            free_win = total_win
        else:
            # We're in base game mode - entire win goes to base games
            base_win = total_win
            free_win = 0

        self.final_win = total_win
        self.book.payout_multiplier = self.final_win
        self.book.basegame_wins = base_win
        self.book.freegame_wins = free_win
