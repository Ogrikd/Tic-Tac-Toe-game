import random
import time
from players import HumanPlayer, AIPlayer


class TicTacToe:
    """Manages the Tic-Tac-Toe game state and logic."""

    def __init__(self):
        self.board = [' ' for _ in range(9)]  # A single list to rep 3x3 board
        self.current_winner = None  # Keep track of winner!

    def print_board(self):
        # This gets the rows of the board
        for row in [self.board[i * 3:(i + 1) * 3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')

    @staticmethod
    def print_board_nums():
        # 0 | 1 | 2 etc (tells us what number corresponds to what box)
        number_board = [[str(i + 1) for i in range(j * 3, (j + 1) * 3)] for j in range(3)]
        for row in number_board:
            print('| ' + ' | '.join(row) + ' |')

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def make_move(self, square, letter, simulate=False):
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.check_win(square, letter):
                self.current_winner = letter
            return True
        return False

    def undo_move(self, square):
        """Reverts a move, used for AI simulation."""
        self.board[square] = ' '
        self.current_winner = None

    def check_win(self, square, letter):
        # Check the row
        row_ind = square // 3
        row = self.board[row_ind * 3: (row_ind + 1) * 3]
        if all([spot == letter for spot in row]):
            return True

        # Check the column
        col_ind = square % 3
        column = [self.board[col_ind + i * 3] for i in range(3)]
        if all([spot == letter for spot in column]):
            return True

        # Check diagonals (only if the move is on a diagonal)
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([spot == letter for spot in diagonal2]):
                return True
        return False

    def is_tie(self):
        return ' ' not in self.board


def play(game, x_player, o_player, print_game=True):
    """The main game loop."""
    if print_game:
        print("Welcome to Tic-Tac-Toe!")
        game.print_board_nums()

    letter = 'X'  # Starting letter
    while game.available_moves():
        if letter == 'O':
            player = o_player
        else:
            player = x_player

        move = player.get_move(game)
        game.make_move(move, letter)

        if print_game:
            print(f'\n{letter} makes a move to square {move + 1}')
            game.print_board()
            print('')

        if game.current_winner:
            if print_game:
                print(f'{letter} wins!')
            return letter  # Ends the loop and exits the game

        # Alternate letters
        letter = 'O' if letter == 'X' else 'X'

        # Add a brief pause to make the AI's turn feel more natural
        if letter == 'O' and isinstance(o_player, AIPlayer):
            time.sleep(0.8)

    if print_game and not game.current_winner:
        print('It\'s a tie!')
    return None
