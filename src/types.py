from enum import Enum


class CellState(Enum):
    HIDDEN = "hidden"
    REVEALED = "revealed"
    FLAGGED = "flagged"


class Cell:
    def __init__(self, is_mine: bool = False):
        self.is_mine = is_mine
        self.state = CellState.HIDDEN
        self.adjacent_mines = 0


class GameStatus(Enum):
    PLAYING = "playing"
    WON = "won"
    LOST = "lost"


class GameResult(Enum):
    SUCCESS = "success"
    GAME_OVER = "game_over"
    ALREADY_REVEALED = "already_revealed"
    INVALID_MOVE = "invalid_move"
