
import pygame
import game
import bot
import asyncio

pygame.init()

width = 500
height = 600

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("MergeMind")

white = (255,255,255)
background = (250,248,239)
grid_color =(187,173,160)

board = game.new_board()
print(board)

font = pygame.font.SysFont("arial",35,bold=True)
title_font= pygame.font.SysFont("arial",45,bold=True)
running =True
over = False
score = 0
moves = 0
best_score = 0
try:
    file = open("best.txt","r")
    best_score = int(file.read())
    file.close()
except:
    best_score = 0
ai_play = False
async def main():
    global running,board,over,score,moves,best_score,ai_play
    while running:
        screen.fill(background)
        title = title_font.render("MergeMind",True,(100,90,80))
    
        screen.blit(title,(135,10))
        score_font = pygame.font.SysFont("arial",24,bold = True)
        score_text = score_font.render("Score:" + str(score),True,(150,110,80))
        screen.blit(score_text,(35,65))
        moves_text = score_font.render("Moves:" +str(moves),True,(150,110,80))
        screen.blit(moves_text,(360,65))

        if score > best_score:
            best_score = score

            file = open("best.txt","w")
            file.write(str(best_score))
            file.close()

            
        

        for r in range(4):
            for c in range(4):
                x = 35+c * 110
                y = 100 + r * 110

                value = board[r][c]
                color= grid_color

                if value == 2:
                    color = (238,228,218)
                elif value == 4:
                    color = (237,224,200)
                elif value == 8:
                    color =(245,149,99)
                elif value ==16:
                    color=(245,149,99)
                elif value == 32:
                    color =(246,124,95)
                elif value == 64:
                    color =(246,94,59)
                elif value >=128:
                    color =(237,207,114)

                pygame.draw.rect(screen,color,(x,y,100,100),border_radius=6)

                if value != 0:
                    text=font.render(str(value),True,(80,70,60))
                    text_rect=text.get_rect(center =(x + 50,y +50))
                    screen.blit(text,text_rect)
        if ai_play and not over:
            direction = bot.get_move(board)

            if direction:
                old_board = [row[:]for row in board]
                score += game.move(board,direction)

                if board != old_board:
                    moves += 1

            else:
                over = True

            await asyncio.sleep(0.3)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    ai_play = not ai_play
                elif over:
                    if event.key == pygame.K_r:
                        board = game.new_board() 
                        over = False 
                        ai_play = False 
                        score = 0
                        moves = 0

                elif not over and not ai_play: 
                    old_board =[row[:] for row in board]
                    if event.key == pygame.K_LEFT:
                        score += game.move(board,"left")

                    elif event.key==pygame.K_RIGHT:
                        score += game.move(board,"right")
                    elif event.key == pygame.K_UP:
                        score += game.move(board,"up")
                    elif event.key == pygame.K_DOWN:
                        score += game.move(board,"down")

                    if board != old_board:
                        moves += 1
        if game.game_over(board):
            over = True
        if over:
            pygame.draw.rect(screen,(238,232,220),(25,150,450,450),border_radius=12)
            
            text = title_font.render("GAME OVER",True,(180,50,50))
            text_rect=text.get_rect(center=(250,220))
            screen.blit(text,text_rect)

            final_score = font.render("FINAL SCORE:" + str(score),True,(100,90,80))
            final_rect = final_score.get_rect(center=(250,300))
            screen.blit(final_score,final_rect)

            best = font.render("BEST SCORE:" + str(best_score),True,(100,130,150))
            best_rect = best.get_rect(center=(250,360))
            screen.blit(best,best_rect)

            restart = font.render("Press R to Restart",True,(100,90,80))
            restart_rect = restart.get_rect(center=(250,420))
            screen.blit(restart,restart_rect)
            
        pygame.display.update()
        await asyncio.sleep(0)

        
    pygame.quit()



    for row in board:
        print(row)
asyncio.run(main())