"""Game rules and win/draw detection logic."""
from typing import List, Tuple


class GameRules:
    """Handles game rules and win/draw detection."""

    GRID_SIZE = 3

    @staticmethod
    def check_winner(board: List[List[str]]) -> bool:
        """
        Check if there's a winner on the board.
        Returns True if a winner is found, False otherwise.
        """
        # Check rows
        for row in board:
            if row[0] == row[1] == row[2] and row[0] != "":
                return True

        # Check columns
        for col in range(GameRules.GRID_SIZE):
            if (board[0][col] == board[1][col] == board[2][col]
                    and board[0][col] != ""):
                return True

        # Check diagonals
        if (board[0][0] == board[1][1] == board[2][2]
                and board[0][0] != ""):
            return True

        if (board[0][2] == board[1][1] == board[2][0]
                and board[0][2] != ""):
            return True

        return False

    @staticmethod
    def is_draw(board: List[List[str]]) -> bool:
        """Check if the board is full (draw condition)."""
        for row in board:
            if "" in row:
                return False
        return True

    @staticmethod
    def get_winner(board: List[List[str]]) -> str:
        """
        Get the winner ('X' or 'O').
        Returns empty string if no winner.
        """
        # Check rows
        for row in board:
            if row[0] == row[1] == row[2] and row[0] != "":
                return row[0]

        # Check columns
        for col in range(GameRules.GRID_SIZE):
            if (board[0][col] == board[1][col] == board[2][col]
                    and board[0][col] != ""):
                return board[0][col]

        # Check diagonals
        if (board[0][0] == board[1][1] == board[2][2]
                and board[0][0] != ""):
            return board[0][0]

        if (board[0][2] == board[1][1] == board[2][0]
                and board[0][2] != ""):
            return board[0][2]

        return ""

    @staticmethod
    def is_valid_move(board: List[List[str]], row: int, col: int) -> bool:
        """Check if a move is valid (cell is empty and in bounds)."""
        if 0 <= row < GameRules.GRID_SIZE and 0 <= col < GameRules.GRID_SIZE:
            return board[row][col] == ""
        return False
