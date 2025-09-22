import random
import time


class Player:
    """Base class for a player in the Tic-Tac-Toe game."""

    def __init__(self, letter):
        # letter is 'X' or 'O'
        self.letter = letter

    def get_move(self, game):
        # All players must have a way to get their next move
        pass


class HumanPlayer(Player):
    """A player controlled by a human user."""

    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        valid_square = False
        val = None
        while not valid_square:
            square = input(self.letter + '\'s turn. Input move (1-9): ')
            try:
                val = int(square) - 1
                if val in game.available_moves():
                    valid_square = True
                else:
                    print('Invalid square. Try again.')
            except ValueError:
                print('Invalid input. Please enter a number.')
        return val


class AIPlayer(Player):
    """A player controlled by a simple rule-based AI."""

    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        # First, check if the AI can win in the next move
        for square in game.available_moves():
            game.make_move(square, self.letter, simulate=True)
            if game.current_winner == self.letter:
                game.undo_move(square)  # undo the simulated move
                return square
            game.undo_move(square)  # undo the simulated move

        # Then, check if the opponent can win, and block them
        opponent_letter = 'O' if self.letter == 'X' else 'X'
        for square in game.available_moves():
            game.make_move(square, opponent_letter, simulate=True)
            if game.current_winner == opponent_letter:
                game.undo_move(square)
                return square
            game.undo_move(square)

        # Otherwise, take a random available square
        return random.choice(game.available_moves())

