# Tic-Tac-Toe Game - Layered Architecture Refactor

A professional-grade Tic-Tac-Toe game built with Pygame, refactored to follow a **Layered Architecture** pattern for improved maintainability, testability, and scalability.

## Quick Start

```bash
pip install -r requirements.txt
python main.py
```

## Features

✅ **Layered Architecture** - Professional code organization with clear separation of concerns  
✅ **Single-Player Mode** - Play against an unbeatable AI using minimax algorithm  
✅ **Multiplayer Mode** - Play against another player on the same machine  
✅ **Modern UI** - Clean Pygame interface with mode selection and results  
✅ **Testable Code** - Each layer can be tested independently  
✅ **Extensible Design** - Easy to add features (sound, difficulty levels, new UIs)  
✅ **Well-Documented** - Full architecture and migration guides included  

## Architecture Overview

This project demonstrates professional software architecture with **5 distinct layers**:

```
┌─────────────────────────────────────────────────────────┐
│                   main.py (Entry Point)                  │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│  TicTacToeApplication (Application/Orchestration Layer)  │
│  - Routes between UI, Game Logic, and AI                │
│  - Manages application state and timing                 │
└─┬──────────────┬──────────────┬─────────────┬──────────┘
  │              │              │             │
  ▼              ▼              ▼             ▼
┌────────┐  ┌─────────┐  ┌──────────┐  ┌─────────────┐
│  UI    │  │ Game    │  │   AI     │  │   Models    │
│ Layer  │  │ Logic   │  │  Layer   │  │    Layer    │
│        │  │ Layer   │  │          │  │             │
├────────┤  ├─────────┤  ├──────────┤  ├─────────────┤
│Renderer│  │Rules    │  │AIPlayer  │  │GameState    │
│Input   │  │Engine   │  │minimax   │  │GameMode     │
│        │  │         │  │algorithm │  │Board        │
└────────┘  └─────────┘  └──────────┘  └─────────────┘
```

### Layer Responsibilities

| Layer | Responsibility | Location |
|-------|---|---|
| **Models** | Data structures, enums, board state | `models/` |
| **Game Logic** | Rules engine, game flow, state updates | `game/` |
| **AI** | Minimax algorithm, move selection | `ai/` |
| **UI** | Rendering, input handling, display | `ui/` |
| **Application** | Orchestrates all layers, main loop | `tictactoe.py` |

## Project Structure

```
test/
├── models/              # Data models and enums
│   ├── __init__.py
│   ├── enums.py        # GameState, GameMode
│   └── board.py        # Board class and configuration
├── game/               # Game logic and rules
│   ├── __init__.py
│   ├── game_engine.py  # Main game orchestrator
│   └── rules.py        # Win/draw detection, validation
├── ai/                 # Artificial intelligence
│   ├── __init__.py
│   └── ai_player.py    # Minimax algorithm implementation
├── ui/                 # User interface
│   ├── __init__.py
│   ├── renderer.py     # Pygame rendering
│   └── input_handler.py # Event processing
├── tictactoe.py        # Application orchestrator
├── main.py             # Entry point
├── requirements.txt    # Dependencies
├── ARCHITECTURE.md     # Detailed architecture guide
├── MIGRATION_GUIDE.md  # Refactoring guide with examples
└── README.md           # This file
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Steps

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Game

```bash
python main.py
```

## How to Play

1. **Mode Selection**: Choose between "Single Player" (vs Bot) or "Multiplayer"
2. **Gameplay**: 
   - Click on empty cells to place your mark
   - X goes first
   - Get 3 in a row (horizontal, vertical, or diagonal) to win
3. **Game End**: 
   - After game ends, click "Play Again" to return to mode selection
   - Play another game or switch modes

## Code Example: Layered Request Flow

Here's how a player move flows through all layers:

### 1️⃣ UI Layer - Capture Input
```python
# ui/input_handler.py
def process_events(self):
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.events.append({'type': 'click', 'pos': event.pos})
```

### 2️⃣ Application Layer - Route Request
```python
# tictactoe.py
def handle_game_play(self):
    click_pos = self.input_handler.get_click_position()
    if click_pos:
        row, col = self.renderer.cell_from_click(click_pos)
        if self.game_engine.make_move(row, col):
            # Trigger AI for single-player
            if self.game_engine.game_mode == GameMode.SINGLE_PLAYER:
                self.bot_thinking = True
```

### 3️⃣ Game Logic Layer - Apply Rules
```python
# game/game_engine.py
def make_move(self, row: int, col: int) -> bool:
    # Validate move
    if not self.rules.is_valid_move(self.board.cells, row, col):
        return False
    
    # Update board (model)
    self.board.set_cell(row, col, self.current_player)
    
    # Check win/draw conditions
    self.update_game_state()
    
    # Switch player
    if self.game_state == GameState.PLAYING:
        self.current_player = "O" if self.current_player == "X" else "X"
    
    return True
```

### 4️⃣ AI Layer - Find Best Move (Single-Player Only)
```python
# ai/ai_player.py
def get_best_move(self, board: List[List[str]]):
    """Uses minimax to find optimal move"""
    best_score = -float('inf')
    best_move = None
    
    for row, col in self._get_available_moves(board):
        board[row][col] = self.ai_symbol
        score = self._minimax(board, 0, False)
        board[row][col] = ""
        
        if score > best_score:
            best_score = score
            best_move = (row, col)
    
    return best_move
```

### 5️⃣ UI Layer - Render Results
```python
# ui/renderer.py
def draw_game_board(self, board, game_mode, game_state, bot_thinking):
    self.screen.fill(ColorScheme.BACKGROUND)
    self._draw_grid()
    self._draw_marks(board)
    
    if game_state != GameState.PLAYING:
        self._draw_result(game_state)
        self._draw_play_again_button()
```

## Architecture Benefits

### Testability
Each layer can be tested independently without UI or side effects:

```python
# Test game rules without running Pygame
from game.rules import GameRules

def test_winner_detection():
    board = [["X", "X", "X"], ["", "", ""], ["", "", ""]]
    assert GameRules.check_winner(board) == True
```

### Reusability
AI algorithm works independently of the game:

```python
from ai import AIPlayer

ai = AIPlayer()
best_move = ai.get_best_move(any_board_configuration)  # Works anywhere!
```

### Extensibility
Add new features without modifying existing code:

```python
# Add sound support
# ui/audio.py (new file)
class AudioManager:
    def play_move_sound(self): ...

# Just wire into application layer
self.audio_manager = AudioManager()
self.audio_manager.play_move_sound()  # Works!
```

## Comparison: Before vs After

| Aspect | Before (Monolithic) | After (Layered) |
|--------|---|---|
| **Main File** | 500+ lines | 150 lines + focused modules |
| **Testability** | Difficult | Easy (test each layer) |
| **Code Reuse** | Low (tied to game) | High (logic is independent) |
| **Maintainability** | Hard to find code | Clear module organization |
| **Adding Features** | Risk breaking existing code | Add new modules safely |

## Key Design Patterns

This project demonstrates several professional software patterns:

1. **Layered Architecture** - Horizontal layer separation
2. **Model-View-Controller** - Separation of data, view, and logic
3. **Facade Pattern** - Application layer coordinates complexity
4. **Strategy Pattern** - AI strategy is pluggable
5. **Minimax Algorithm** - Game AI strategy

## Documentation

For detailed information:

- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Complete architecture explanation, design principles, and extension points
- **[MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)** - Step-by-step refactoring guide showing before/after code examples

## Future Enhancement Ideas

Following the layered architecture, you can easily add:

- 🔊 **Sound Effects** - Create new `AudioManager` in UI layer
- 📊 **Statistics** - Track wins/losses without modifying game logic
- 🎮 **Difficulty Levels** - Add easy/medium/hard AI modes
- 🌐 **Web UI** - Create Flask/React UI layer, reuse game logic
- 🔄 **Online Multiplayer** - Add networking layer
- ⏹️ **Replay System** - Record and replay games

## Requirements

- Python 3.7+
- Pygame 2.0+

See [requirements.txt](requirements.txt) for exact versions.

## Learning Value

This project is educational and demonstrates:

- How to refactor monolithic code into professional architecture
- Separation of concerns and single responsibility principle
- Professional code organization and structure
- How to build testable, maintainable applications
- Practical AI implementation with minimax algorithm

## License

This project is open source and free to use, modify, and learn from.

---

**Start with [ARCHITECTURE.md](ARCHITECTURE.md) to understand the design, or [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md) to see how the refactoring was done!**
