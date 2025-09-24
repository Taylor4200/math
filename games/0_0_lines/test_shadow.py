"""Quick shadow_spins RTP test only."""

from gamestate import GameState
from game_config import GameConfig
from src.state.run_sims import create_books

if __name__ == "__main__":
    # Quick test parameters for shadow_spins only
    num_threads = 8  # Reduced for faster testing
    batching_size = 10000  # Smaller batches
    compression = True
    profiling = False

    # Only test shadow_spins with smaller sample
    num_sim_args = {
        "shadow_spins": int(1e4),   # 10 thousand for quick test
    }

    config = GameConfig()
    gamestate = GameState(config)
    
    print("=== QUICK SHADOW_SPINS RTP TEST ===")
    print(f"Testing {num_sim_args['shadow_spins']} shadow_spins simulations...")
    
    # Only run shadow_spins
    create_books(
        gamestate,
        config,
        num_sim_args,
        batching_size,
        num_threads,
        compression,
        profiling,
    )
    
    print("=== SHADOW_SPINS TEST COMPLETE ===")
    print("Check the output for shadow_spins RTP results.") 