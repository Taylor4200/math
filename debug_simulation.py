import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'games/0_0_lines'))

from gamestate import GameState
from game_config import GameConfig

def test_single_simulation():
    """Test a single simulation to see what's happening."""
    print("=== Testing Single Simulation ===")
    
    # Create config and gamestate
    config = GameConfig()
    gamestate = GameState(config)
    
    # Set up for a single simulation
    gamestate.sim = 1
    gamestate.criteria = "0"  # Test with "0" distribution
    
    print(f"Initial book events: {len(gamestate.book.events)}")
    
    # Test draw_board
    print("Calling draw_board...")
    try:
        gamestate.draw_board(emit_event=True)
        print(f"After draw_board - events: {len(gamestate.book.events)}")
        
        if gamestate.book.events:
            print(f"First event: {gamestate.book.events[0]}")
        else:
            print("No events generated!")
            
    except Exception as e:
        print(f"Error in draw_board: {e}")
        import traceback
        traceback.print_exc()
    
    # Test the full simulation
    print("\n=== Testing Full Simulation ===")
    try:
        gamestate.run_spin(1)
        print(f"After run_spin - events: {len(gamestate.book.events)}")
        
        if gamestate.book.events:
            print(f"First event: {gamestate.book.events[0]}")
        else:
            print("No events generated in full simulation!")
            
    except Exception as e:
        print(f"Error in run_spin: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_single_simulation() 