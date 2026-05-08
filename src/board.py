import random
from typing import List

from src.types import CellState


class Cell:
    def __init__(self, is_mine: bool = False):
        self.is_mine = is_mine
        self.state = CellState.HIDDEN
        self.adjacent_mines = 0

    def __repr__(self) -> str:
        return f"Cell(is_mine={self.is_mine}, state={self.state.value}, adjacent_mines={self.adjacent_mines})"


def create_board(rows: int, cols: int, mines: int) -> List[List[Cell]]:
    board = [[Cell() for _ in range(cols)] for _ in range(rows)]
    
    mine_positions = set()
    while len(mine_positions) < mines:
        row = random.randint(0, rows - 1)
        col = random.randint(0, cols - 1)
        mine_positions.add((row, col))
    
    for row, col in mine_positions:
        board[row][col].is_mine = True
    
    for row in range(rows):
        for col in range(cols):
            if not board[row][col].is_mine:
                board[row][col].adjacent_mines = get_adjacent_mines(board, row, col)
    
    return board


def reveal_cell(board: List[List[Cell]], row: int, col: int) -> Cell:
    if board[row][col].state == CellState.FLAGGED:
        return board[row][col]
    
    board[row][col].state = CellState.REVEALED
    return board[row][col]


def flag_cell(board: List[List[Cell]], row: int, col: int) -> None:
    if board[row][col].state == CellState.HIDDEN:
        board[row][col].state = CellState.FLAGGED
    elif board[row][col].state == CellState.FLAGGED:
        board[row][col].state = CellState.HIDDEN


def get_adjacent_mines(board: List[List[Cell]], row: int, col: int) -> int:
    rows = len(board)
    cols = len(board[0])
    count = 0
    
    for dr in range(-1, 2):
        for dc in range(-1, 2):
            if dr == 0 and dc == 0:
                continue
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < rows and 0 <= new_col < cols:
                if board[new_row][new_col].is_mine:
                    count += 1
    
    return count


def is_won(board: List[List[Cell]]) -> bool:
    for row in board:
        for cell in row:
            if not cell.is_mine and cell.state != CellState.REVEALED:
                return False
    return True


def is_lost(board: List[List[Cell]]) -> bool:
    for row in board:
        for cell in row:
            if cell.is_mine and cell.state == CellState.REVEALED:
                return True
    return False
