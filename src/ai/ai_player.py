"""AI player implementation using minimax algorithm."""
from typing import List, Tuple, Optional


class AIPlayer:
    """
    Implements AI strategy for single-player mode.
    Uses minimax algorithm to find optimal moves.
    """

    def __init__(self, ai_symbol: str = "O", player_symbol: str = "X"):
        """Initialize AI player."""
        self.ai_symbol = ai_symbol
        self.player_symbol = player_symbol

    def get_best_move(self, board: List[List[str]]) -> Optional[Tuple[int, int]]:
        """
        Find the best move for the AI using minimax algorithm.
        Returns (row, col) or None if no moves available.
        """
        available_moves = self._get_available_moves(board)
        if not available_moves:
            return None

        best_score = -float('inf')
        best_move = None

        for row, col in available_moves:
            # Simulate the move
            board[row][col] = self.ai_symbol
            score = self._minimax(board, 0, False)
            board[row][col] = ""

            if score > best_score:
                best_score = score
                best_move = (row, col)

        return best_move

    def _minimax(self, board: List[List[str]], depth: int, is_maximizing: bool) -> int:
        """
        Minimax algorithm to evaluate board positions.
        Returns a score: 1 if AI wins, -1 if player wins, 0 for draw.
        """
        # Check terminal states
        winner = self._get_winner(board)
        if winner == self.ai_symbol:
            return 1
        elif winner == self.player_symbol:
            return -1

        # Check for draw
        if self._is_board_full(board):
            return 0

        available_moves = self._get_available_moves(board)

        if is_maximizing:
            # AI's turn - try to maximize score
            best_score = -float('inf')
            for row, col in available_moves:
                board[row][col] = self.ai_symbol
                score = self._minimax(board, depth + 1, False)
                board[row][col] = ""
                best_score = max(score, best_score)
            return best_score
        else:
            # Player's turn - try to minimize score
            best_score = float('inf')
            for row, col in available_moves:
                board[row][col] = self.player_symbol
                score = self._minimax(board, depth + 1, True)
                board[row][col] = ""
                best_score = min(score, best_score)
            return best_score

    @staticmethod
    def _get_available_moves(board: List[List[str]]) -> List[Tuple[int, int]]:
        """Get list of empty cells (available moves)."""
        moves = []
        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] == "":
                    moves.append((row, col))
        return moves

    @staticmethod
    def _is_board_full(board: List[List[str]]) -> bool:
        """Check if board is full."""
        for row in board:
            if "" in row:
                return False
        return True

    @staticmethod
    def _get_winner(board: List[List[str]]) -> str:
        """
        Check if there's a winner.
        Returns the winner symbol ('X' or 'O') or empty string.
        """
        # Check rows
        for row in board:
            if row[0] == row[1] == row[2] and row[0] != "":
                return row[0]

        # Check columns
        for col in range(3):
            if board[0][col] == board[1][col] == board[2][col] and board[0][col] != "":
                return board[0][col]

        # Check diagonals
        if board[0][0] == board[1][1] == board[2][2] and board[0][0] != "":
            return board[0][0]

        if board[0][2] == board[1][1] == board[2][0] and board[0][2] != "":
            return board[0][2]

        return ""
