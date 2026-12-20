
import pygame
import game
import bot

pygame.init()

width = 500
height = 600

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("2048 Mind")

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
best_score = 0
ai_play = False

while running:
    screen.fill(background)
    title = title_font.render("2048 Mind",True,(100,90,80))
   
    screen.blit(title,(135,20))
    score_font = pygame.font.SysFont("arial",24,bold = True)
    score_text = font.render("Score:" + str(score),True,(150,110,80))
    screen.blit(score_text,(35,65))

    if score > best_score:
        best_score = score
        best_text = score_font.render("Best:" + str(best_score),True,(100,130,150))
        screen.blit(best_text,(300,50))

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
            score += game.move(board,direction)
        else:
            over = True

        pygame.time.delay(300)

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
            elif not ai_play: 
                if event.key == pygame.K_LEFT:
                    score += game.move(board,"left")

                elif event.key==pygame.K_RIGHT:
                    score += game.move(board,"right")
                elif event.key == pygame.K_UP:
                    score += game.move(board,"up")
                elif event.key == pygame.K_DOWN:
                   score += game.move(board,"down")
    if game.game_over(board):
        over = True
    if over:
            text = title_font.render("GAME OVER",True,(180,50,50))
            screen.blit(text,(135,250))
    
            restart = font.render("Press R to Restart",True,(100,90,80))
            
            screen.blit(restart,(115,310))
            
    pygame.display.update()

    
pygame.quit()



for row in board:
    print(row)