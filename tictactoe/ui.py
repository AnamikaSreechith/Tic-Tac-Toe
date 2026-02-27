"""
ui.py - Terminal display for Tic-Tac-Toe
"""

import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_board(board):
    """Prints the board in a readable format."""
    print("\n")
    print("  Position Reference:       Current Board:")
    print("  ┌───┬───┬───┐             ┌───┬───┬───┐")
    print(f"  │ 1 │ 2 │ 3 │             │ {board[0]} │ {board[1]} │ {board[2]} │")
    print("  ├───┼───┼───┤             ├───┼───┼───┤")
    print(f"  │ 4 │ 5 │ 6 │             │ {board[3]} │ {board[4]} │ {board[5]} │")
    print("  ├───┼───┼───┤             ├───┼───┼───┤")
    print(f"  │ 7 │ 8 │ 9 │             │ {board[6]} │ {board[7]} │ {board[8]} │")
    print("  └───┴───┴───┘             └───┴───┴───┘")
    print()


def print_banner():
    clear_screen()
    print("=" * 50)
    print("       TIC-TAC-TOE AI  (Minimax + Alpha-Beta)")
    print("=" * 50)
    print("  You are X   |   AI is O")
    print("  Enter position (1-9) to make your move")
    print("=" * 50)


def get_human_move(available_moves):
    """Prompts the user for a valid move (1-9 input mapped to 0-8 index)."""
    while True:
        try:
            move = int(input("  Your move (1-9): ")) - 1  # Convert to 0-indexed
            if move in available_moves:
                return move
            else:
                print("  ❌ Invalid move! That cell is either taken or out of range. Try again.")
        except ValueError:
            print("  ❌ Please enter a number between 1 and 9.")


def print_result(winner):
    if winner == 'X':
        print("  🎉 Congratulations! You WIN! (This shouldn't happen vs perfect AI...)")
    elif winner == 'O':
        print("  🤖 AI WINS! Better luck next time.")
    else:
        print("  🤝 It's a DRAW! Well played!")


def ask_play_again():
    choice = input("\n  Play again? (y/n): ").strip().lower()
    return choice == 'y'