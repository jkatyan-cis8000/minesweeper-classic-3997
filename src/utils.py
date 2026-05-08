from typing import Tuple


def validate_move(game, row: int, col: int) -> Tuple[bool, str]:
    if row < 0 or row >= game.board_rows:
        return False, "Row index out of bounds"
    if col < 0 or col >= game.board_cols:
        return False, "Column index out of bounds"
    return True, ""


def format_cell(cell) -> str:
    if cell.state == CellState.HIDDEN:
        return "."
    elif cell.state == CellState.FLAGGED:
        return "F"
    elif cell.is_mine:
        return "*"
    else:
        return str(cell.adjacent_mines) if cell.adjacent_mines > 0 else " "
