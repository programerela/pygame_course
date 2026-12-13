import pygame
from settings import TILESIZE, WIDTH, HEIGHT, FPS, BACKGROUND_COLOR
from player import Player
from enemy import Enemy
from dungeon import draw_map
from items import Weapon, Potion

def is_adjacent(a_col, a_row, b_col, b_row):
    distance = abs(a_col - b_col) + abs(a_row - b_row)
    return distance == 1

def player_attack(player, enemies):
    for enemy in enemies:
        if is_adjacent(player.col, player.row, enemy.col, enemy.row):
            enemy.take_damage(player.attack_power)
            return enemy #vraca neprijatelja koji je napadnut
    return None

def enemy_attack(player, enemies):
    for enemy in enemies:
        if is_adjacent(player.col, player.row, enemy.col, enemy.row):
            player.take_damage(enemy.attack_power)
            return enemy
    return None

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Skeletris")
clock = pygame.time.Clock()

player = Player(1, 1)
potion = Potion(20)
potion_available = True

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
            elif event.key == pygame.K_SPACE:
                target = player_attack(player, enemies)
                enemies = [enemy for enemy in enemies if enemy.is_alive()]
                if target is not None:
                    enemy_attack(player, enemies)
            elif event.key == pygame.K_h:
                if potion_available:
                    potion.use(player)
                    potion_available = False
    
    screen.fill(BACKGROUND_COLOR)
    draw_map(screen)
    
    player.draw(screen)
    
    for enemy in enemies:
        enemy.draw(screen)
        
    font = pygame.font.Font(None, 24)
    for enemy in enemies:
        hp_text = font.render(f"HP: {enemy.health}", True, (255, 255, 255))
        screen.blit(hp_text, (enemy.col * TILESIZE, enemy.row * TILESIZE - 18))
    
    hp_text = font.render(f"HP: {player.health}", True, (255, 255, 255))
    screen.blit(hp_text, (player.col * TILESIZE, player.row * TILESIZE - 18))
    
    pygame.display.flip()
    clock.tick(FPS)
pygame.quit()