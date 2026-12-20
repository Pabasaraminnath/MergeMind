import game
import math

def copy_board(board):
    return [row[:]for row in board]

def evaluate(board):
    empty = 0
    score = 0

    for r in range(4):
        for c in range(4):
            value = board[r][c]