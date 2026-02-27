"""
ai.py - Minimax Algorithm with Alpha-Beta Pruning
The AI is unbeatable — it will always win or draw.
"""

from game import HUMAN, AI, EMPTY


def score(winner):
    """Assign a score based on the outcome."""
    if winner == AI:
        return 10
    elif winner == HUMAN:
        return -10
    return 0  # Draw


def minimax(game, depth, is_maximizing, alpha, beta):
    """
    Minimax algorithm with Alpha-Beta Pruning.
    
    - is_maximizing: True when it's the AI's turn (maximizer)
    - alpha: best score the maximizer can guarantee
    - beta:  best score the minimizer can guarantee
    """
    winner = game.check_winner()
    if winner is not None:
        return score(winner)

    if is_maximizing:
        best_score = float('-inf')
        for move in game.get_available_moves():
            game.make_move(move, AI)
            s = minimax(game, depth + 1, False, alpha, beta)
            game.undo_move(move)
            best_score = max(best_score, s)
            alpha = max(alpha, best_score)
            if beta <= alpha:
                break  # Beta cut-off (pruning)
        return best_score
    else:
        best_score = float('inf')
        for move in game.get_available_moves():
            game.make_move(move, HUMAN)
            s = minimax(game, depth + 1, True, alpha, beta)
            game.undo_move(move)
            best_score = min(best_score, s)
            beta = min(beta, best_score)
            if beta <= alpha:
                break  # Alpha cut-off (pruning)
        return best_score


def get_best_move(game):
    """
    Returns the best move index for the AI using Minimax + Alpha-Beta Pruning.
    """
    best_score = float('-inf')
    best_move = None

    for move in game.get_available_moves():
        game.make_move(move, AI)
        s = minimax(game, 0, False, float('-inf'), float('inf'))
        game.undo_move(move)

        if s > best_score:
            best_score = s
            best_move = move

    return best_move