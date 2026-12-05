import pygame
from settings import TILESIZE

ENEMY_COLOR = (220, 75, 85)

class Enemy:
    def __init__(self, col, row, health=50):
        self.col = col
        self.row = row
        self.health = health
    
    def draw(self, screen):
        x = self.col * TILESIZE
        y = self.row * TILESIZE
        rect = pygame.Rect(x, y, TILESIZE, TILESIZE)
        pygame.draw.rect(screen, ENEMY_COLOR, rect)