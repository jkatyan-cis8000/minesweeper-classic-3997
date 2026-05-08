# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

```
src/
├── __init__.py           # Package initialization
├── constants.py          # Difficulty levels, grid sizes, mine counts
├── board.py              # Board state, mine placement, cell revelation
├── game.py               # Game logic: win/loss conditions, turn management
├── ui.py                 # Terminal rendering, user input handling
└── utils.py              # Helper functions (validation, formatting)
```

- `src/constants.py`: Defines three difficulty levels with their grid dimensions and mine counts
- `src/board.py`: Manages the grid, mine placement, adjacent mine counting, and cell states
- `src/game.py`: Tracks game state (playing/lost/won), handles moves, manages flagging
- `src/ui.py`: Renders the board, processes user clicks and flag commands
- `src/utils.py`: Common utilities used across modules

## Interfaces

### Board Module (`src/board.py`)
- `create_board(rows, cols, mines) -> list[list[Cell]]`: Initialize grid with random mine placement
- `reveal_cell(board, row, col) -> Cell`: Uncover a cell, return its new state
- `flag_cell(board, row, col) -> None`: Toggle flag on a cell
- `get_adjacent_mines(board, row, col) -> int`: Count mines adjacent to a cell
- `is_won(board) -> bool`: Check if all non-mine cells are revealed
- `is_lost(board) -> bool`: Check if any mine was revealed

### Game Module (`src/game.py`)
- `create_game(level: str) -> Game`: Initialize game with difficulty level
- `make_move(game, row, col) -> GameResult`: Process a cell reveal
- `toggle_flag(game, row, col) -> GameResult`: Process a flag toggle
- `get_game_status(game) -> GameStatus`: Return current game state

### UI Module (`src/ui.py`)
- `render_board(board, show_mines=False) -> str`: Generate string representation of board
- `parse_input(input_str) -> tuple[str, int, int]`: Parse user commands
- `main()`: Game loop entry point

### Constants Module (`src/constants.py`)
- `DIFFICULTIES = { ... }`: Dict mapping level names to (rows, cols, mines)

### Shared Types
```python
class CellState(Enum):
    HIDDEN = "hidden"
    REVEALED = "revealed"
    FLAGGED = "flagged"

class Cell:
    is_mine: bool
    state: CellState
    adjacent_mines: int  # 0 if not revealed or no adjacent mines

class GameStatus(Enum):
    PLAYING = "playing"
    WON = "won"
    LOST = "lost"

class GameResult(Enum):
    SUCCESS = "success"
    GAME_OVER = "game_over"
    ALREADY_REVEALED = "already_revealed"
    INVALID_MOVE = "invalid_move"
```

## Shared Data Structures

### Cell Representation
- `is_mine`: Boolean indicating if cell contains a mine
- `state`: One of HIDDEN, REVEALED, FLAGGED
- `adjacent_mines`: Integer count of adjacent mines (only meaningful when revealed)

### Difficulty Levels
```python
DIFFICULTIES = {
    "beginner":  {"rows": 9, "cols": 9, "mines": 10},
    "intermediate": {"rows": 16, "cols": 16, "mines": 40},
    "expert": {"rows": 16, "cols": 30, "mines": 99}
}
```

## External Dependencies

- **No external dependencies required**: The game uses only Python standard library
- Basic data structures (lists, enums, classes)
- Standard library: `random` for mine placement, `enum` for states
