from src.board import create_board, reveal_cell, flag_cell, is_won, is_lost, get_adjacent_mines
from src.constants import DIFFICULTIES
from src.types import GameStatus, GameResult, CellState


class Game:
    def __init__(self, level: str):
        diff = DIFFICULTIES[level]
        self.board = create_board(diff["rows"], diff["cols"], diff["mines"])
        self.board_rows = diff["rows"]
        self.board_cols = diff["cols"]
        self.mine_count = diff["mines"]
        self.status = GameStatus.PLAYING

    def to_dict(self):
        return {
            "board": [
                [
                    {
                        "is_mine": cell.is_mine,
                        "state": cell.state.value,
                        "adjacent_mines": cell.adjacent_mines,
                    }
                    for cell in row
                ]
                for row in self.board
            ],
            "board_rows": self.board_rows,
            "board_cols": self.board_cols,
            "mine_count": self.mine_count,
            "status": self.status.value,
        }


def create_game(level: str) -> Game:
    return Game(level)


def make_move(game, row: int, col: int) -> GameResult:
    if game.status != GameStatus.PLAYING:
        return GameResult.INVALID_MOVE

    cell = game.board[row][col]

    if cell.state == CellState.REVEALED:
        return GameResult.ALREADY_REVEALED

    if cell.state == CellState.FLAGGED:
        return GameResult.INVALID_MOVE

    reveal_cell(game.board, row, col)

    if is_lost(game.board):
        game.status = GameStatus.LOST
        return GameResult.GAME_OVER

    if is_won(game.board):
        game.status = GameStatus.WON

    return GameResult.SUCCESS


def toggle_flag(game, row: int, col: int) -> GameResult:
    if game.status != GameStatus.PLAYING:
        return GameResult.INVALID_MOVE

    cell = game.board[row][col]

    if cell.state == CellState.REVEALED:
        return GameResult.ALREADY_REVEALED

    flag_cell(game.board, row, col)
    return GameResult.SUCCESS


def get_game_status(game) -> GameStatus:
    return game.status
