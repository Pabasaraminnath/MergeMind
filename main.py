import game

board = [
    [2, 0, 2, 0],
    [0, 4, 0, 4],
    [2, 2, 2, 0],
    [0, 0, 0, 0]
]

game.move_left(board)


for row in board:
    print(row)