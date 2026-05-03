"""Core game engine - orchestrates game flow."""
from models import Board, GameState, GameMode
from game.rules import GameRules


class GameEngine:
    """
    Main game engine that manages game flow and state.
    Separates game logic from UI concerns.
    """

    def __init__(self, game_mode: GameMode = GameMode.MULTIPLAYER):
        """Initialize the game engine."""
        self.board = Board()
        self.current_player = "X"
        self.game_state = GameState.PLAYING
        self.game_mode = game_mode
        self.rules = GameRules()

    def reset(self):
        """Reset the game to initial state."""
        self.board.reset()
        self.current_player = "X"
        self.game_state = GameState.PLAYING

    def make_move(self, row: int, col: int) -> bool:
        """
        Make a move on the board.
        Returns True if move was successful, False otherwise.
        """
        if not self.rules.is_valid_move(self.board.cells, row, col):
            return False

        # Place the mark
        self.board.set_cell(row, col, self.current_player)

        # Check game state
        self.update_game_state()

        # Switch player if game is still playing
        if self.game_state == GameState.PLAYING:
            self.current_player = "O" if self.current_player == "X" else "X"

        return True

    def update_game_state(self):
        """Check for win or draw and update game state."""
        if self.rules.check_winner(self.board.cells):
            # Current player has won
            self.game_state = GameState.X_WINS if self.current_player == "X" else GameState.O_WINS
        elif self.rules.is_draw(self.board.cells):
            self.game_state = GameState.DRAW

    def is_game_over(self) -> bool:
        """Check if the game is over."""
        return self.game_state != GameState.PLAYING

    def get_winner(self) -> str:
        """Get the winner ('X', 'O', or empty string if no winner)."""
        return self.rules.get_winner(self.board.cells)

    def set_game_mode(self, game_mode: GameMode):
        """Set the game mode."""
        self.game_mode = game_mode

    def get_available_moves(self) -> list:
        """Get list of available moves."""
        return self.board.get_empty_cells()
