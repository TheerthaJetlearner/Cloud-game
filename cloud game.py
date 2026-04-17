import pygame
pygame.init()

clock = pygame.time.Clock()
fps = 60

screen_width = 800
screen_height = 600

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Moving Cloud")

bg = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/cloud game/images/sky.png")
bg = pygame.transform.scale(bg, (screen_width, screen_height))
cloud = pygame.image.load ("/Users/amritanitin/Desktop/propython game developer/cloud game/images/cloud.png")

cloud_scroll = 0
scroll_speed = 4
cloud_width = cloud.get_width()

run = True
while run:
     clock.tick(fps)
     screen.blit(bg, (0,0))
     screen.blit(cloud, (cloud_scroll,450))
     cloud_scroll -= scroll_speed
     if cloud_scroll <- cloud_width: 
         cloud_scroll = screen_width

     for event in pygame.event.get():
             if event.type == pygame.QUIT:
                run = False

     pygame.display.update()
    


