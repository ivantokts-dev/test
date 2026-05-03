"""Game state and mode enumerations."""
from enum import Enum


class GameState(Enum):
    """Enum to track the current game state."""
    MODE_SELECTION = 0
    PLAYING = 1
    X_WINS = 2
    O_WINS = 3
    DRAW = 4


class GameMode(Enum):
    """Enum to track the game mode."""
    SINGLE_PLAYER = 1
    MULTIPLAYER = 2
