import pygame
from settings import WIDTH, HEIGHT, FPS, BACKGROUND_COLOR
from player import Player
from enemy import Enemy
from dungeon import draw_map

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Skeletris")
clock = pygame.time.Clock()

player = Player(1, 1)
enemies =[Enemy(3, 3), Enemy(12, 6)]

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player.move(-1, 0)
            elif event.key == pygame.K_RIGHT:
                player.move(1, 0)
            elif event.key == pygame.K_UP:
                player.move(0, -1)
            elif event.key == pygame.K_DOWN:
                player.move(0, 1)
    
    screen.fill(BACKGROUND_COLOR)
    draw_map(screen)
    
    player.draw(screen)
    
    for enemy in enemies:
        enemy.draw(screen)
    
    pygame.display.flip()
    clock.tick(FPS)
pygame.quit()