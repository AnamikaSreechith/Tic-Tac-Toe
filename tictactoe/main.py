"""
main.py - Tic-Tac-Toe AI Entry Point
Run this file to start the game: python main.py
"""

from game import TicTacToe, HUMAN, AI
from ai import get_best_move
from ui import (
    print_banner,
    print_board,
    get_human_move,
    print_result,
    ask_play_again
)


def play_game():
    game = TicTacToe()
    print_banner()

    # Ask who goes first
    print("\n  Who goes first?")
    print("  1. Human (X)")
    print("  2. AI (O)")
    choice = input("  Enter 1 or 2: ").strip()
    if choice == '2':
        game.current_player = AI

    while not game.is_game_over():
        print_board(game.board)

        if game.current_player == HUMAN:
            print("  Your turn (X):")
            move = get_human_move(game.get_available_moves())
            game.make_move(move, HUMAN)
        else:
            print("  AI is thinking... 🤔")
            move = get_best_move(game)
            game.make_move(move, AI)
            print(f"  AI chose position {move + 1}")

        game.switch_player()

    # Game over
    print_board(game.board)
    winner = game.check_winner()
    print_result(winner)


def main():
    while True:
        play_game()
        if not ask_play_again():
            print("\n  Thanks for playing! Goodbye! 👋\n")
            break


if __name__ == "__main__":
    main()