from Tic_Tac_Toe_game import TicTacToe, play
from players import HumanPlayer, AIPlayer


# Call the main game loop
if __name__ == '__main__':
    human = HumanPlayer('X')
    ai = AIPlayer('O')
    tictactoe_game = TicTacToe()
    play(tictactoe_game, human, ai)
