from game_override import GameStateOverride
from game_events import update_grid_mult_event


class GameState(GameStateOverride):
    """Core function handling simulation results."""

    def run_spin(self, sim):
        if sim % 1000 == 0:  # Print every 1000th spin for progress tracking
            print(f"🎮 Spin {sim}")
        self.reset_seed(sim)
        self.repeat = True
        tumble_count = 0
        iteration = 0
        while self.repeat:
            iteration += 1
            if iteration > 50:  # Reduced safety check to prevent infinite loops
                print(f"ERROR: Spin {sim} exceeded 50 iterations, breaking")
                break

            # Reset simulation variables and draw a new board based on the betmode criteria.
            self.reset_book()
            self.draw_board()

            self.get_clusters_update_wins()
            self.emit_tumble_win_events()

            # Track total tumble wins for this spin
            total_tumble_win = 0
            while self.win_data["totalWin"] > 0 and not (self.wincap_triggered):
                tumble_count += 1
                
                # Add current win to total tumble win
                total_tumble_win += self.win_data["totalWin"]
                
                # Check if we've already hit max win - if so, stop immediately
                if total_tumble_win * self.cascading_multiplier >= self.config.wincap:
                    break
                
                self.tumble_game_board()
                self.get_clusters_update_wins()
                self.emit_tumble_win_events()
            
            # Apply cascading multiplier to the TOTAL tumble win, not individual tumbles
            if total_tumble_win > 0:
                # Apply current multiplier to total tumble win
                final_win = total_tumble_win * self.cascading_multiplier
                self.win_data["totalWin"] = final_win

                # Set the final win directly in the win manager
                # This ensures clean RTP calculation without double-counting
                self.win_manager.set_spin_win(final_win)

                # Only update multiplier if we had multiple tumbles (cascading effect)
                if tumble_count > 1:
                    self.update_cascading_multiplier()



            self.set_end_tumble_event()
            # Note: update_gametype_wins is called in imprint_wins() at the end of the simulation

            if self.check_fs_condition() and self.check_freespin_entry():
                self.run_freespin_from_base()

            self.evaluate_finalwin()
            self.check_repeat()

            # Debug: Check repeat status
            if sim % 10000 == 0:
                print(f"Spin {sim}: repeat={self.repeat}, final_win={self.final_win}")

        # Update gametype wins before imprinting
        self.win_manager.update_gametype_wins(self.gametype)

        # Debug: Check if spin completed
        if sim % 10000 == 0:
            print(f"Spin {sim}: Completed successfully")

        self.imprint_wins()

    def run_freespin(self):
        self.reset_fs_spin()
        while self.fs < self.tot_fs:
            self.update_freespin()
            self.draw_board()
            update_grid_mult_event(self)
            # Apply game-specific actions (i.e special symbol attributes before or after evaluation)

            self.get_clusters_update_wins()
            self.emit_tumble_win_events()
            # Track total tumble wins for this free spin
            total_tumble_win = 0
            tumble_count = 0
            while self.win_data["totalWin"] > 0 and not (self.wincap_triggered):
                tumble_count += 1
                # Add current win to total tumble win
                total_tumble_win += self.win_data["totalWin"]
                
                # Check if we've already hit max win - if so, stop immediately
                if total_tumble_win * self.cascading_multiplier >= self.config.wincap:
                    break
                
                self.tumble_game_board()
                self.get_clusters_update_wins()
                self.emit_tumble_win_events()
            
            # Apply cascading multiplier to the TOTAL tumble win
            if total_tumble_win > 0:
                # Apply current multiplier to total tumble win
                final_win = total_tumble_win * self.cascading_multiplier
                self.win_data["totalWin"] = final_win

                # Set the final win directly in the win manager
                self.win_manager.set_spin_win(final_win)

                # Only update multiplier if we had multiple tumbles (cascading effect)
                if tumble_count > 1:
                    self.update_cascading_multiplier()

            self.set_end_tumble_event()
            # Note: update_gametype_wins is called in imprint_wins() at the end of the simulation

            if self.check_fs_condition():
                self.update_fs_retrigger_amt()

        self.end_freespin()
