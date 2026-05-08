import sys
from typing import Tuple

from src.board import create_board, get_adjacent_mines
from src.constants import DIFFICULTIES
from src.game import create_game, make_move, toggle_flag, get_game_status
from src.types import CellState, GameStatus, GameResult
from src.utils import validate_move, format_cell


def render_board(board, show_mines: bool = False) -> str:
    rows = len(board)
    cols = len(board[0])
    
    lines = []
    
    header = "   " + " ".join(f"{i:2d}" for i in range(cols))
    lines.append(header)
    
    for i, row in enumerate(board):
        line = f"{i:2d} "
        for cell in row:
            if cell.state == CellState.HIDDEN:
                line += " . "
            elif cell.state == CellState.FLAGGED:
                line += " F "
            elif cell.is_mine:
                if show_mines:
                    line += " * "
                else:
                    line += " X "
            else:
                line += f" {cell.adjacent_mines if cell.adjacent_mines > 0 else ' '} "
        lines.append(line)
    
    return "\n".join(lines)


def parse_input(input_str: str) -> Tuple[str, int, int]:
    parts = input_str.strip().split()
    if len(parts) != 3:
        raise ValueError("Input must be in format: <action> <row> <col>")
    
    action, row_str, col_str = parts
    
    if action not in ("r", "f", "reveal", "flag"):
        raise ValueError("Action must be 'r', 'f', 'reveal', or 'flag'")
    
    row = int(row_str)
    col = int(col_str)
    
    return action, row, col


def main():
    print("Minesweeper Classic")
    print("Difficulty levels: beginner, intermediate, expert")
    
    level = input("Choose difficulty (beginner/intermediate/expert): ").strip().lower()
    
    if level not in DIFFICULTIES:
        print("Invalid difficulty. Using beginner.")
        level = "beginner"
    
    game = create_game(level)
    
    while get_game_status(game) == GameStatus.PLAYING:
        print("\n" + render_board(game.board))
        print("\nCommands: r <row> <col> (reveal), f <row> <col> (flag)")
        
        try:
            cmd = input("> ").strip()
            if not cmd:
                continue
            
            action, row, col = parse_input(cmd)
            
            if action in ("r", "reveal"):
                result = make_move(game, row, col)
                if result == GameResult.GAME_OVER:
                    print("\n" + render_board(game.board, show_mines=True))
                    print("Game Over! You hit a mine.")
                    break
                elif result == GameResult.ALREADY_REVEALED:
                    print("Cell already revealed.")
                elif result == GameResult.INVALID_MOVE:
                    print("Invalid move.")
            elif action in ("f", "flag"):
                result = toggle_flag(game, row, col)
                if result == GameResult.ALREADY_REVEALED:
                    print("Cell already revealed.")
                elif result == GameResult.INVALID_MOVE:
                    print("Invalid move.")
        
        except ValueError as e:
            print(f"Error: {e}")
        except IndexError:
            print("Invalid coordinates.")
    
    if get_game_status(game) == GameStatus.WON:
        print("\nCongratulations! You won!")
    
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
