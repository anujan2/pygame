import pygame
pygame.init()
BLACK=(0,0,0)
screen= pygame.display.set_mode((500,500))
pygame.display.set_caption ("pygame Activity ")
background = pygame .image.load('background.jpg')
background=pygame.transform.scale(background,(500,500))
character  =  pygame.image.load('superman.jpg')
background=pygame.transform .scale (character,(100,150))
font=pygame.image .load ('superman.jpg')
font=pygame.font.Font(None,50)
text=font.render("hello", True,BLACK)
running =True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
             running=False
    screen.blit(background,(0,0))
    screen.blit(character,(0,0))
    screen.blit(text,(0,0))
    pygame.display.flip()


