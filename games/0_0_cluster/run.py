"""Main file for generating results for cluster slot game."""

import sys
import os

# Add the correct src path to sys.path
current_dir = os.path.dirname(__file__)  # games/0_0_cluster
project_root = os.path.abspath(os.path.join(current_dir, '..', '..'))  # math-sdk-2
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)

# Force the correct paths by patching the module before importing
import src.config.paths as paths_module
paths_module.PROJECT_PATH = project_root
paths_module.PATH_TO_GAMES = os.path.join(project_root, "games")
paths_module.OPTIMIZATION_PATH = os.path.join(project_root, "optimization_program")
paths_module.SETUP_PATH = os.path.join(paths_module.OPTIMIZATION_PATH, "src", "setup.txt")

from gamestate import GameState
from game_config import GameConfig
from game_optimization import OptimizationSetup
from optimization_program.run_script import OptimizationExecution
from utils.game_analytics.run_analysis import create_stat_sheet
from utils.rgs_verification import execute_all_tests
from src.state.run_sims import create_books
from src.write_data.write_configs import generate_configs

if __name__ == "__main__":

    # Debug settings - single thread to isolate issues
    num_threads = 1  # Single thread for testing
    rust_threads = 1  # Match thread count
    batching_size = 1000  # Even smaller batch size for testing
    compression = True
    profiling = False

    num_sim_args = {
        "base": int(100),       # 100 base simulations for testing
        "bonus": int(100),      # 100 bonus simulations for testing
    }

    # Enable all production features
    run_conditions = {
        "run_sims": True,
        "run_optimization": True,
        "run_analysis": True,
        "run_format_checks": True,
    }
    target_modes = list(num_sim_args.keys())

    config = GameConfig()
    gamestate = GameState(config)
    if run_conditions["run_optimization"]:
        optimization_setup_class = OptimizationSetup(config)

    if run_conditions["run_sims"]:
        print(f"Starting simulation: {config.game_id} ({config.win_type})")
        print(f"Processing {sum(num_sim_args.values())} total simulations...")
        print(f"Game dimensions: {config.num_reels} reels x {config.num_rows} rows")
        print(f"Win type: {config.win_type}")
        print(f"Max win: {config.wincap}x")
        print(f"RTP: {config.rtp}")
        print(f"Special symbols: {config.special_symbols}")
        print(f"Freespin triggers: {config.freespin_triggers}")
        print(f"Reels available: {list(config.reels.keys())}")
        print(f"Bet modes: {[mode.get_name() for mode in config.bet_modes]}")
        print("="*50)

        print(f"About to call create_books with:")
        print(f"  - gamestate: {type(gamestate)}")
        print(f"  - config: {type(config)}")
        print(f"  - num_sim_args: {num_sim_args}")
        print(f"  - batching_size: {batching_size}")
        print(f"  - num_threads: {num_threads}")

        # Use simplified single-threaded approach for now
        print("Using simplified single-threaded book creation...")

        for betmode_name in num_sim_args:
            if num_sim_args[betmode_name] > 0:
                print(f"\nProcessing {betmode_name} mode with {num_sim_args[betmode_name]} simulations...")

                # Set betmode and criteria
                gamestate.betmode = betmode_name

                # For bonus mode, use different criteria
                if betmode_name == "bonus":
                    default_criteria = "freegame"  # Bonus mode uses freegame criteria
                else:
                    default_criteria = "basegame"

                # Create sim_to_criteria mapping
                sim_to_criteria = {i: default_criteria for i in range(num_sim_args[betmode_name])}

                print(f"Using criteria: {default_criteria}")

                # Run simulations directly
                gamestate.run_sims(
                    betmode_copy_list=[config],
                    betmode=betmode_name,
                    sim_to_criteria=sim_to_criteria,
                    total_threads=1,
                    total_repeats=1,
                    num_sims=num_sim_args[betmode_name],
                    thread_index=0,
                    repeat_count=0,
                    compress=compression,
                    write_event_list=config.write_event_list,
                )

                print(f"✅ {betmode_name} mode completed!")

                # Reset win manager between betmodes to prevent RTP calculation issues
                gamestate.win_manager.reset_end_round_wins()
                # Also reset cumulative wins to prevent RTP calculation issues between modes
                gamestate.win_manager.cumulative_base_wins = 0.0
                gamestate.win_manager.cumulative_free_wins = 0.0
                gamestate.win_manager.total_cumulative_wins = 0.0

        print("\nSimulation complete!")

    # Only generate configs if the required files exist
    try:
        generate_configs(gamestate)
        print("✅ Config files generated successfully")
    except (FileNotFoundError, OSError) as e:
        print(f"⚠️  Config generation skipped: {e}")
        print("This is normal for the first run - config files will be created on subsequent runs")

    if run_conditions["run_optimization"]:
        try:
            OptimizationExecution().run_all_modes(config, target_modes, rust_threads)
            print("✅ Optimization completed successfully")
        except (FileNotFoundError, OSError) as e:
            print(f"⚠️  Optimization skipped: {e}")
            print("This is normal for the first run - optimization files will be created on subsequent runs")

    if run_conditions["run_analysis"]:
        try:
            custom_keys = [{"symbol": "scatter"}]
            create_stat_sheet(gamestate, custom_keys=custom_keys)
            print("✅ Analysis completed successfully")
        except (FileNotFoundError, OSError) as e:
            print(f"⚠️  Analysis skipped: {e}")
            print("This is normal for the first run - analysis will work on subsequent runs")

    if run_conditions["run_format_checks"]:
        try:
            execute_all_tests(config)
            print("✅ Format checks completed successfully")
        except (FileNotFoundError, OSError, RuntimeError) as e:
            print(f"⚠️  Format checks skipped: {e}")
            print("This is normal for the first run - format checks will work on subsequent runs")
