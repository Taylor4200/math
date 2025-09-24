import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.events.events import reveal_event
from src.state.books import Book

# Create a mock gamestate for testing
class MockGameState:
    def __init__(self):
        self.config = MockConfig()
        self.board = []
        self.book = Book(1, "test")
        self.gametype = "basegame"
        self.reel_positions = [0, 0, 0, 0, 0]
        self.anticipation = [0, 0, 0, 0, 0]
        self.top_symbols = None
        self.bottom_symbols = None

class MockConfig:
    def __init__(self):
        self.num_reels = 5
        self.num_rows = [3, 3, 3, 3, 3]
        self.special_symbols = {"wild": ["W"], "scatter": ["S"]}
        self.include_padding = False

class MockSymbol:
    def __init__(self, name):
        self.name = name
        self.special = name in ["W", "S"]
    
    def get_attribute(self, attr):
        return False

# Create a mock board
mock_gamestate = MockGameState()
mock_gamestate.board = [
    [MockSymbol("L1"), MockSymbol("L2"), MockSymbol("L3")],
    [MockSymbol("L4"), MockSymbol("L5"), MockSymbol("H1")],
    [MockSymbol("H2"), MockSymbol("H3"), MockSymbol("H4")],
    [MockSymbol("W"), MockSymbol("L1"), MockSymbol("L2")],
    [MockSymbol("L3"), MockSymbol("L4"), MockSymbol("L5")]
]

# Test the reveal_event function
try:
    reveal_event(mock_gamestate)
    print("reveal_event executed successfully")
    print(f"Number of events: {len(mock_gamestate.book.events)}")
    if mock_gamestate.book.events:
        print(f"First event: {mock_gamestate.book.events[0]}")
    else:
        print("No events were added")
except Exception as e:
    print(f"Error in reveal_event: {e}")
    import traceback
    traceback.print_exc() 