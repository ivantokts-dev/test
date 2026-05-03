"""Board data model and configuration."""
from dataclasses import dataclass, field
from typing import List


@dataclass
class BoardConfig:
    """Configuration for the game board."""
    grid_size: int = 3
    cell_size: int = 200
    line_width: int = 12
    mark_size: int = 60


@dataclass
class Board:
    """Represents the game board state."""
    grid_size: int = 3
    _cells: List[List[str]] = field(default_factory=lambda: [["" for _ in range(3)] for _ in range(3)])

    @property
    def cells(self) -> List[List[str]]:
        """Get the board cells."""
        return self._cells

    def get_cell(self, row: int, col: int) -> str:
        """Get the value at a specific cell."""
        if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
            return self._cells[row][col]
        return ""

    def set_cell(self, row: int, col: int, value: str) -> bool:
        """Set a cell value. Returns True if successful."""
        if 0 <= row < self.grid_size and 0 <= col < self.grid_size and self._cells[row][col] == "":
            self._cells[row][col] = value
            return True
        return False

    def is_cell_empty(self, row: int, col: int) -> bool:
        """Check if a cell is empty."""
        if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
            return self._cells[row][col] == ""
        return False

    def is_full(self) -> bool:
        """Check if all cells are filled."""
        for row in self._cells:
            if "" in row:
                return False
        return True

    def get_empty_cells(self) -> List[tuple]:
        """Get list of empty cell coordinates."""
        empty_cells = []
        for row in range(self.grid_size):
            for col in range(self.grid_size):
                if self._cells[row][col] == "":
                    empty_cells.append((row, col))
        return empty_cells

    def reset(self):
        """Reset the board to initial state."""
        self._cells = [["" for _ in range(self.grid_size)] for _ in range(self.grid_size)]
