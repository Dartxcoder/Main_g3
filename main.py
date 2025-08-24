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
#load laser image here
YELLOW_LAZER = pygame.image.load(os.path.join("assets","pixel_laser_yellow.png"))
GREEN_LAZER = pygame.image.load(os.path.join("assets","pixel_laser_green.png"))
RED_LASER = pygame.image.load(os.path.join("assets","pixel_laser_red.png"))
BLUE_LASER  = pygame.image.load(os.path.join("assets","pixel_laser_blue.png"))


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
        #pygame.draw.rect(window,"red",(self.x,self.y,50,50))
        window.blit(self.ship_img,(self.x,self.y))

    def get_width(self):
        return self.ship_img.get_width()
    
    def get_heigth(self):
        return self.ship_img.get_height()



class Player(Ship):#HERE WE CREATE A INHERITANCE CLASS OF A PLAYER(IT INHERIT SHIP CLASS)
    def __init__(self, x, y, health=100):
        super().__init__(x, y, health)#this line means call __init__ function from the inherited class
        self.ship_img = YELLOW_SPACE_SHIP
        self.lazer_img = YELLOW_LAZER
        self.mask = pygame.mask.from_surface(self.ship_img)#HERE MASK IS USE BCOZ IF WE USE RECTANGLE(RECT) SO IN CASE THEP PIXEL DOESN'T TOUCH THE PLAYER BUT WE OUT BCOZ RECT TOUCH SO IN THAT CASE WE USE MASK SO THAT IT COUNT PIXEL IF OUR PIXEL IS SAFE SO WE DOEDN'T OUT 
        self.max_health = health



#HERE WE CREATE A DRAW METHOD TO DRAW EVERTHING IN THE GAME WINDOW
def draw(lives,level,player):
    WIN.blit(BG, (0,0))

    lives_label = main_font.render(f"LIVES: {lives}",1,"red")
    WIN.blit(lives_label,(10,10))

    level_label = main_font.render(f"LEVELS: {level}",1,"red")
    WIN.blit(level_label,(WIDTH-10-level_label.get_width(),10))

    player.drawship(WIN)

    pygame.display.update()

    


#this is our main function
def main():
    run=True
    FPS=60#HERE WE SET FPS
    LIVES = 5#HERE WE SET LIVES
    LEVElS = 1#HERE WE SET LEVEL

    player_vel =5#HERE WE SET VELOCITY

    clock=pygame.time.Clock()#HERE WE USE TIME METHOD TO USE CLOCK ATTRIBUTE TO SET FPS
    player=Player(300,500)#HERE WE CALL CLASS INSIDE  VARIABLE
    
    while run:
        clock.tick (FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run=False
                break

        keys=pygame.key.get_pressed()
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player.x+player_vel+player.get_width()<WIDTH:
            player.x+=player_vel
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player.x-player_vel>0:
            player.x-=player_vel
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and player.y-player_vel>0:
            player.y-=player_vel
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and player.y+player_vel+player.get_heigth() <HEIGHT:
            player.y+=player_vel
        #to use multiple keys for a single function put that keys inside tuple


        draw(LIVES,LEVElS,player)
    pygame.quit()




if __name__ == "__main__":
    main()




'''
change all ship variable to player

inside draw function
    ship.drawship(WIN)
ship=Ship(300,500)
keys=pygame.key.get_pressed()
        if keys[pygame.K_RIGHT] or keys[pygame.K_d] and ship.x+player_vel<WIDTH-52:
            ship.x+=player_vel
        if keys[pygame.K_LEFT] or keys[pygame.K_a] and ship.x-player_vel>1:
            ship.x-=player_vel
        if keys[pygame.K_UP] or keys[pygame.K_w] and ship.y-player_vel>52:
            ship.y-=player_vel
        if keys[pygame.K_DOWN] or keys[pygame.K_s] and ship.y+player_vel<HEIGHT-52:
            ship.y+=player_vel
'''