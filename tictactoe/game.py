"""
game.py - Tic-Tac-Toe board and game logic
"""

HUMAN = 'X'
AI = 'O'
EMPTY = ' '


class TicTacToe:
    def __init__(self):
        self.board = [EMPTY] * 9  # 3x3 board as a flat list
        self.current_player = HUMAN

    def reset(self):
        self.board = [EMPTY] * 9
        self.current_player = HUMAN

    def get_available_moves(self):
        return [i for i, cell in enumerate(self.board) if cell == EMPTY]

    def make_move(self, index, player):
        """Place a mark on the board. Returns True if successful."""
        if self.board[index] == EMPTY:
            self.board[index] = player
            return True
        return False

    def undo_move(self, index):
        self.board[index] = EMPTY

    def check_winner(self):
        """Returns the winner ('X' or 'O'), 'Draw', or None if game is ongoing."""
        win_combos = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
            (0, 4, 8), (2, 4, 6)               # diagonals
        ]
        for a, b, c in win_combos:
            if self.board[a] == self.board[b] == self.board[c] != EMPTY:
                return self.board[a]

        if EMPTY not in self.board:
            return 'Draw'

        return None  # Game still ongoing

    def is_game_over(self):
        return self.check_winner() is not None

    def switch_player(self):
        self.current_player = AI if self.current_player == HUMAN else HUMAN