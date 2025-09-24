from game_calculations import GameCalculations
from src.calculations.cluster import Cluster
from game_events import update_grid_mult_event
from src.events.events import update_freespin_event


class GameExecutables(GameCalculations):
    """Game dependent grouped functions."""

    def reset_grid_mults(self):
        """Initialize grid for cascading multiplier system."""
        # Position multipliers are not used in cascading system
        self.position_multipliers = [
            [0 for _ in range(self.config.num_rows[reel])] for reel in range(self.config.num_reels)
        ]

    def update_cascading_multiplier(self):
        """Double the cascading multiplier after each tumble win."""
        if self.win_data["totalWin"] > 0:
            # Double the multiplier (1x -> 2x -> 4x -> 8x -> etc.)
            self.cascading_multiplier *= 2
            # Cap at maximum board multiplier (1024x)
            self.cascading_multiplier = min(self.cascading_multiplier, self.config.maximum_board_mult)
            update_grid_mult_event(self)
        # Reset multiplier if no win (tumble failed)
        else:
            self.cascading_multiplier = 1

    def get_clusters_update_wins(self):
        """Find clusters on board and update win manager."""
        clusters = Cluster.get_clusters(self.board, "")

        return_data = {
            "totalWin": 0,
            "wins": [],
        }

        # During tumbles, don't apply cascading multiplier - it will be applied at the end
        self.board, self.win_data = self.evaluate_clusters_with_cascading_mult(
            config=self.config,
            board=self.board,
            clusters=clusters,
            cascading_multiplier=1,  # No multiplier during tumbles
            return_data=return_data,
        )

        # DON'T call Cluster.record_cluster_wins - we'll handle win recording after applying cascading multiplier
        # Cluster.record_cluster_wins(self)
        # Don't update win_manager tumble_win - it will be set after cascading multiplier
        # self.win_manager.tumble_win = self.win_data["totalWin"]

    def update_freespin(self) -> None:
        """Called before a new reveal during freegame."""
        self.fs += 1
        update_freespin_event(self)
        self.win_manager.reset_spin_win()
        self.tumblewin_mult = 0
        self.win_data = {}



    def check_freespin_entry(self, scatter_key: str = "scatter") -> bool:
        """Check if free spins should be triggered based on scatter symbols."""
        try:
            # Count scatter symbols on the board
            scatter_count = len(self.special_syms_on_board.get(scatter_key, []))
            
            # Check if we have enough scatters to trigger free spins
            if scatter_count >= 3:  # Minimum 3 scatters required
                return True
                
        except (AttributeError, KeyError, TypeError):
            pass
        return False
