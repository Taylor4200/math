#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Use importlib to handle the module name with numbers
import importlib.util

def test_reveal_event():
    print("Testing reveal_event function...")
    
    # Import the modules using importlib
    spec = importlib.util.spec_from_file_location("game_config", "games/0_0_lines/game_config.py")
    game_config_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(game_config_module)
    GameConfig = game_config_module.GameConfig
    
    spec = importlib.util.spec_from_file_location("state", "src/state/state.py")
    state_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(state_module)
    GeneralGameState = state_module.GeneralGameState
    
    spec = importlib.util.spec_from_file_location("events", "src/events/events.py")
    events_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(events_module)
    reveal_event = events_module.reveal_event
    
    # Create a basic config
    config = GameConfig()
    
    # Create a basic gamestate
    class TestGameState(GeneralGameState):
        def assign_special_sym_function(self):
            pass
        
        def run_spin(self, sim):
            pass
            
        def run_freespin(self):
            pass
    
    gamestate = TestGameState(config)
    gamestate.reset_book()
    
    print(f"Initial book events: {len(gamestate.book.events)}")
    
    # Try to call reveal_event
    try:
        reveal_event(gamestate)
        print(f"After reveal_event: {len(gamestate.book.events)}")
        if gamestate.book.events:
            print(f"First event: {gamestate.book.events[0]}")
        else:
            print("No events were added!")
    except Exception as e:
        print(f"Error in reveal_event: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_reveal_event() 