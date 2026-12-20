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
        board[r][c]= 2 if random.random() < 0.9 else 4

def move_left(board):
    score = 0
    for r in range(4):
        nums = []

        for c in range (4):
            if board[r][c] != 0:
                nums.append(board[r][c])
        new_row =[]
        i = 0

        while i < len(nums):
            if i + 1 < len(nums) and nums[i] == nums[i + 1]:
                value = nums[i]* 2
                new_row.append(value)
                score += value
                i += 2
            else:
                new_row.append(nums[i])
                i += 1

        while len(new_row) < 4:
            new_row.append(0)

        board[r]= new_row
    return score

def move_right(board):
    for row in board:
        row.reverse()

    score = move_left(board)
    for row in board:
         row.reverse()

    return score

def move_up(board):
    score = 0
    for c in range(4):
        nums = []

        for r in range(4):
            if board[r][c] != 0:
                nums.append(board[r][c])

        new_col = []
        i = 0

        while i <len(nums):
            if i + 1<len(nums) and nums [i] == nums [i + 1]:
                value = nums[i] * 2
                new_col.append(value)
                score += value
                i += 2
            else:
                new_col.append(nums[i])
                i += 1
        while len(new_col)<4:
            new_col.append(0)

        for r in range (4):
            board[r][c] = new_col[r]

    return score

def move_down(board):
    score = 0
    for c in range(4):
        nums=[]

        for r in range(3,-1,-1):
            if board[r][c] != 0:
                nums.append(board[r][c])

        new_col = []
        i =0

        while i < len(nums):
            if i + 1< len(nums) and nums [i] == nums[i + 1]:
                value = nums[i]*2
                new_col.append(value)
                score += value

                i += 2
            else:
                new_col.append(nums[i])
                i += 1

        while len(new_col)<4:
            new_col.append(0)

        for r in range(4):
          board[3-r][c] = new_col[r]

    return score

def move(board,direction):
    old_board = [row[:]for row in board]
    score = 0 

    if direction == "left":
        score = move_left(board)  
    elif direction == "right":
       score = move_right(board)
    elif direction == "up":
       score = move_up(board)
    elif direction == "down":
       score = move_down(board)

    if board != old_board:
        add_tile(board)
        return score

    return 0

def game_over(board):
    for r in range(4):
        for c in range(4):
            if board[r][c] == 0:
                return False

            if c < 3 and board[r][c]== board[r][c + 1]:
                return False
            if r < 3 and board[r][c] == board[r + 1][c]:
                return False
    return True