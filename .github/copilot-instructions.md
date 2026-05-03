# Copilot Instructions - Tic-Tac-Toe Game Project

## Project Overview

This is a professional-grade **Tic-Tac-Toe game** built with **Pygame**, refactored using a **Layered Architecture** pattern for improved maintainability, testability, and scalability.

**Key Features:**
- ✅ Single-Player mode with unbeatable AI (minimax algorithm)
- ✅ Multiplayer mode (same machine)
- ✅ Modern Pygame UI with mode selection
- ✅ Layered architecture with clear separation of concerns
- ✅ Fully testable and extensible

---

## Project Structure

```
test/
├── src/                          # Main source code
│   ├── main.py                  # Entry point
│   ├── tictactoe.py            # Application orchestration
│   ├── ai/                      # AI layer (minimax algorithm)
│   │   ├── __init__.py
│   │   └── ai_player.py
│   ├── game/                    # Game logic layer (rules & engine)
│   │   ├── __init__.py
│   │   ├── game_engine.py
│   │   └── rules.py
│   ├── models/                  # Data models layer
│   │   ├── __init__.py
│   │   ├── board.py
│   │   └── enums.py
│   └── ui/                      # UI layer (Pygame interface)
│       ├── __init__.py
│       ├── input_handler.py
│       └── renderer.py
├── .github/                      # GitHub configurations
│   └── workflows/               # CI/CD workflows (future)
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
└── .copilot-instructions.md     # This file
```

---

## Layered Architecture

```
┌─────────────────────────────────────────────────────────┐
│                 src/main.py (Entry Point)               │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│  TicTacToeApplication (Orchestration/Application Layer) │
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
│Handler │  │         │  │algorithm │  │Board        │
└────────┘  └─────────┘  └──────────┘  └─────────────┘
```

### Layer Responsibilities

1. **UI Layer** (`src/ui/`)
   - Handles all Pygame rendering and user input
   - `renderer.py`: Draws game board, pieces, and UI elements
   - `input_handler.py`: Processes keyboard/mouse events
   - **Rule:** Never directly access game state; communicate through the Application layer

2. **Game Logic Layer** (`src/game/`)
   - Implements game rules and turn management
   - `game_engine.py`: Main game loop and state transitions
   - `rules.py`: Move validation, win/draw detection
   - **Rule:** Pure logic layer with no dependencies on UI or AI

3. **AI Layer** (`src/ai/`)
   - Implements the minimax algorithm for unbeatable AI
   - `ai_player.py`: AI decision making
   - **Rule:** Stateless - takes board state and returns best move

4. **Models Layer** (`src/models/`)
   - Data structures and enums
   - `board.py`: Board representation (3x3 grid)
   - `enums.py`: GameMode (SINGLE_PLAYER, MULTIPLAYER), GameState (RUNNING, WIN, DRAW)

5. **Application Layer** (`src/tictactoe.py`)
   - Orchestrates all layers
   - Routes between UI, game logic, and AI
   - Manages timing and FPS

---

## Coding Guidelines for Copilot

### ✅ DO's

- **Follow the layered architecture strictly** - Each layer has a specific responsibility
- **Keep layers independent** - Minimize coupling between layers
- **Use type hints** - Add type annotations to all functions for clarity
- **Write docstrings** - Document module purpose and key functions
- **Use enums** - Define GameMode and GameState in `models/enums.py`
- **Test each layer independently** - Models and rules can be tested without UI/AI
- **Follow existing patterns** - Study existing code before making changes

### ❌ DON'Ts

- **Don't import from UI in game logic** - One-way dependency: UI depends on game logic
- **Don't hardcode game constants** - Define them in one place
- **Don't put business logic in the renderer** - Keep UI/rendering separate
- **Don't create circular imports** - Each layer must have clear, one-directional dependencies

---

## Development Workflow

### Adding a New Feature

1. **Identify which layer** - Where does this feature belong?
2. **Update models if needed** - Add new enums or data structures
3. **Implement business logic** - Add to appropriate game/AI layer
4. **Connect in UI** - Add rendering/input handling
5. **Wire in Application** - Update `TicTacToeApplication` orchestration

### Example: Adding Difficulty Levels

- **Models Layer:** Add `Difficulty` enum to `models/enums.py`
- **AI Layer:** Modify `AIPlayer` to accept difficulty parameter
- **Game Layer:** Pass difficulty through game state
- **UI Layer:** Add difficulty selection menu
- **Application Layer:** Pass difficulty from UI to AI

---

## Key Dependencies

- **pygame:** GUI framework
- All other code is pure Python (no external dependencies except pygame)

**Install dependencies:**
```bash
pip install -r requirements.txt
python src/main.py
```

---

## When You See Me Ask To...

| Request | Action |
|---------|--------|
| "Add a feature" | Ask which layer it belongs to and follow guidelines above |
| "Fix a bug" | Identify which layer and minimize changes to that layer |
| "Optimize AI" | Focus on `src/ai/ai_player.py` only |
| "Improve UI" | Modify `src/ui/renderer.py` and `input_handler.py` only |
| "Refactor" | Maintain layered architecture; don't cross layer boundaries |
| "Write tests" | Test layers independently (models and logic can be unit tested) |

---

## Important Notes

- **Minimax Algorithm:** The AI uses minimax for perfect play - do not modify unless you fully understand game tree evaluation
- **Pygame Event Loop:** The UI layer handles all Pygame events - new events should be added through `input_handler.py`
- **FPS Control:** Application controls timing via Pygame clock - maintain 60 FPS target in `tictactoe.py`
- **Immutability:** Board state should not be modified in-place; create new Board instances

---

## Questions or Enhancements?

When proposing changes:
1. State which layer is affected
2. Explain why the change improves the architecture
3. Ensure no layer boundaries are violated
4. Update this document if structural changes are made
