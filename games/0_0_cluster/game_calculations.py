import sys
import os

# Add the correct src path to sys.path
current_dir = os.path.dirname(__file__)  # games/0_0_cluster
project_root = os.path.abspath(os.path.join(current_dir, '..', '..'))  # math-sdk-2
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)

from src.executables.executables import Executables
from src.calculations.cluster import Cluster
from src.calculations.board import Board
from config.config import Config


class GameCalculations(Executables):
    """
    This function will override the evaluate_clusters() function in cluster.py
    This is to account for the grid multiplier in winning positions.
    """

    # Override cluster evaluation functions to use cascading multiplier
    def evaluate_clusters_with_cascading_mult(
        self,
        config: Config,
        board: Board,
        clusters: dict,
        cascading_multiplier: int = 1,
        return_data: dict = {"totalWin": 0, "wins": []},
    ) -> type:
        """
        Determine payout amount from cluster, using cascading multiplier applied to entire spin win.
        Game specific function which applies global cascading multiplier to all wins.
        """
        exploding_symbols = []
        total_win = 0
        for sym in clusters:
            for cluster in clusters[sym]:
                syms_in_cluster = len(cluster)
                if (syms_in_cluster, sym) in config.paytable:
                    sym_win = config.paytable[(syms_in_cluster, sym)]
                    # DON'T apply cascading multiplier here - it will be applied to total spin win
                    total_win += sym_win
                    json_positions = [{"reel": p[0], "row": p[1]} for p in cluster]

                    central_pos = Cluster.get_central_cluster_position(json_positions)
                    return_data["wins"] += [
                        {
                            "symbol": sym,
                            "clusterSize": syms_in_cluster,
                            "win": sym_win,  # Use base win amount, multiplier applied to total spin
                            "positions": json_positions,
                            "meta": {
                                "globalMult": cascading_multiplier,
                                "clusterMult": 1,  # No per-position multipliers in cascading system
                                "cascadingMult": cascading_multiplier,
                                "winWithoutMult": sym_win,
                                "overlay": {"reel": central_pos[0], "row": central_pos[1]},
                            },
                        }
                    ]

                    for positions in cluster:
                        board[positions[0]][positions[1]].explode = True
                        if {
                            "reel": positions[0],
                            "row": positions[1],
                        } not in exploding_symbols:
                            exploding_symbols.append({"reel": positions[0], "row": positions[1]})

        return_data["totalWin"] += total_win

        return board, return_data
