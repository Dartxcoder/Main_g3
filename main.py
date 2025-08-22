#HERE WE IMPORT ALL IMPORTANT MODULES
import pygame
import os
import time
import random
pygame.font.init()#HERE WE INITIALISE FONTS IN CODE

#HERE WE SET AND DEFINE MAIN GAME WINDOW
WIDTH,HEIGHT = 650,650
WIN = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("space invader")

#HERE WE SET FONT AND FONT SIZE IN VARIABLE
main_font = pygame.font.SysFont("comicsans",30 )



#LOAD IMAGES HERE BELOW:-
#1st load ENEMY spaceship images
RED_SPACE_SHIP = pygame.image.load(os.path.join("assets","pixel_ship_red_small.png"))
GREEN_SPACE_SHIP = pygame.image.load(os.path.join("assets","pixel_ship_green_small.png"))
BLUE_SPACE_SHIP = pygame.image.load(os.path.join("assets","pixel_ship_blue_small.png"))

#load player spaceship
YELLOW_SPACE_SHIP = pygame.image.load(os.path.join("assets","pixel_ship_yellow.png"))

#load background image
BG = pygame.transform.scale(pygame.image.load(os.path.join("assets","background-black.png")),(WIDTH,HEIGHT))

#HERE WE DEFINE A CLASS IN WHICH WE CREATE 2 ATTRIBUTES
class Ship:
    def __init__(self,x,y,health=100):
        self.x=x
        self.y=y
        self.health = health
        self.ship_img = None
        self.lazer_img=None
        self.lasers=[]
        self.cool_down_counter= 0
    
    def drawship(self,window):
        pygame.draw.rect(window,"red",(self.x,self.y,50,50))

        



#HERE WE CREATE A DRAW METHOD TO DRAW EVERTHING IN THE GAME WINDOW
def draw(lives,level,ship):
    WIN.blit(BG, (0,0))
    lives_label = main_font.render(f"LIVES: {lives}",1,"red")
    WIN.blit(lives_label,(10,10))
    level_label = main_font.render(f"LEVELS: {level}",1,"red")
    WIN.blit(level_label,(WIDTH-10-level_label.get_width(),10))
    ship.drawship(WIN)
    pygame.display.update()

    


#this is our main function
def main():
    run=True
    FPS=60#HERE WE SET FPS
    LIVES = 5#HERE WE SET LIVES
    LEVElS = 1#HERE WE SET LEVEL

    player_vel =5#HERE WE SET VELOCITY

    clock=pygame.time.Clock()#HERE WE USE TIME METHOD TO USE CLOCK ATTRIBUTE TO SET FPS
    ship=Ship(300,500)#HERE WE CALL CLASS INSIDE  VARIABLE
    
    while run:
        clock.tick (FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run=False
                break

        keys=pygame.key.get_pressed()
        if keys[pygame.K_RIGHT] and ship.x+player_vel<WIDTH-52:
            ship.x+=player_vel
        if keys[pygame.K_LEFT] and ship.x-player_vel>1:
            ship.x-=player_vel
        if keys[pygame.K_UP] and ship.y-player_vel>52:
            ship.y-=player_vel
        if keys[pygame.K_DOWN] and ship.y+player_vel<HEIGHT-52:
            ship.y+=player_vel
        
        draw(LIVES,LEVElS,ship)
    pygame.quit()




if __name__ == "__main__":
    main()