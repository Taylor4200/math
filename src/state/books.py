"Handles independent simulation events and details."

from copy import deepcopy


class Book:
    "Stores simulation information."

    def __init__(self, book_id: int, criteria: str):
        "Initialize simulation book"
        self.id = book_id
        self.payout_multiplier = 0.0
        self.events = []
        self.criteria = criteria
        self.basegame_wins = 0.0
        self.freegame_wins = 0.0

    def add_event(self, event: dict):
        "Append event to book."
        self.events.append(deepcopy(event))

    def append_book_items(self, event_id: int, appended_info: dict):
        "Modify an existing book event at position 'event_id'"
        for k, v in appended_info.items():
            self.events[event_id][k] = v

    def to_json(self):
        "Return JSON-ready object."
        # Ensure we always have at least a basic state structure
        if not self.events:
            # Create a basic state event if none exist
            basic_board = []
            # Create a 5x3 board as fallback (typical slot machine size)
            for reel in range(5):
                basic_board.append([])
                for row in range(3):
                    basic_board[reel].append({"name": "X", "type": "empty"})
            
            basic_state = {
                "index": 0,
                "type": "reveal",
                "board": basic_board,
                "gameType": self.criteria or "base",
                "anticipation": []
            }
            state_array = [basic_state]
        else:
            state_array = self.events
            
        json_book = {
            "id": self.id,
            "payoutMultiplier": int(round(self.payout_multiplier * 100, 0)),
            "events": self.events,
            "state": state_array,  # Frontend expects 'state' array - map events to state
            "criteria": self.criteria,
            "baseGameWins": self.basegame_wins,
            "freeGameWins": self.freegame_wins,
        }
        return json_book
