import game
import math

def copy_board(board):
    return [row[:]for row in board]

def evaluate(board):
    empty = 0
    score = 0
    smoothness = 0
    order_score = 0

    for r in range(4):
        for c in range(4):
            value = board[r][c]

            if value == 0:
                empty += 1
            else:
                score += math.log2(value)

                if c<3 and board[r][c + 1] != 0:
                    smoothness -= abs(math.log2(value) - math.log2(board[r][c + 1]))
                if r < 3 and board [r + 1][c] != 0:
                    smoothness -= abs(math.log2(value)- math.log2(board[r + 1][c]))
    highest = max(max(row)for row in board)

    if highest in [board[0][0],board[0][3],board[3][0],board[3][3]]:
            score += 10

    for r in range (4):
        for c in range(3):
            if board[r][c] >= board[r][c + 1]:
                order_score += 1

    for c in range(4):
        for r in range(3):
            if board[r][c] >= board[r+1][c]:
                order_score += 1
    return empty * 100 + score + smoothness * 2 + order_score * 5

def move_board(board,direction):
    new_board = copy_board(board)     

    if direction == "left":
        game.move_left(new_board)
    elif direction == "right":
        game.move_right(new_board)
    elif direction == "up":
        game.move_up(new_board)
    elif direction =="down":
        game.move_down(new_board)

    return new_board

def expectimax(board,depth,player):
    if depth == 0 or game.game_over(board):
        return evaluate(board)

    if player:
        best =- float("inf")

        for direction in ["left","right","up","down"]:
            new_board = move_board(board,direction)

            if new_board != board:
                score = expectimax(new_board,depth -1,False)
                best = max(best,score)

        if best == -float("inf")    :
            return evaluate(board)    

        return best
    else:
        empty =[]
        for r in range(4):
            for c in range(4):
                if board[r][c] == 0:
                    empty.append((r,c))

        if not empty:
            return evaluate(board)
        total = 0

        for r,c in empty:
            for value,chance in [(2,0.9),(4,0.1)]:
                new_board = copy_board(board)
                new_board[r][c] = value

                total += chance*expectimax(new_board,depth,True)
    return total/ len(empty)

def get_move(board):
    best_move = None
    best_score= -float("inf")

    for direction in ["left","right","up","down"]:
        new_board = move_board(board,direction)

        if new_board != board:
            score= expectimax(new_board,2,False)

            if score > best_score:
                best_score = score
                best_move = direction

    return best_move

