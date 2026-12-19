import random

def new_board():
    board =[]

    for i in range(4):
        board.append([0,0,0,0])

    add_tile(board)
    add_tile(board)

    return board

def add_tile(board):
    empty =[]

    for r in range (4):
        for c in range (4):
            if board[r][c]== 0:
                empty.append((r,c))

    if empty:
        r,c=random.choice(empty)
        board[r][c]== 2 if random.random() < 0.9 else 4

def move_left(board):
    for r in range(4):
        nums = []

        for c in range (4):
            if board[r][c] != 0:
                nums.append(board[r][c])
        new_row =[]
        i = 0

        while i < len(nums):
            if i + 1 < len(nums) and nums[i] == nums[i + 1]:
                new_row.append(nums[i] * 2)
                i += 1

        while len(new_row) < 4:
            new_row.append(0)

        board[r]= new_row

    return board
        