import pygame
from settings import PLAYER_COLOR, TILESIZE
from dungeon import is_walkable
from items import Weapon

class Player:
    def __init__(self, col, row):
        self.col = col
        self.row = row
        self.health = 100
        self.max_health = 100
        self.weapon = Weapon("Basic Sword", 10)
    
    @property
    def attack_power(self):
        return self.weapon.damage
        
    def move(self, dx, dy):
        new_col = self.col + dx
        new_row = self.row + dy
        if is_walkable(new_col, new_row):
            self.col = new_col
            self.row = new_row
    
    def take_damage(self, amount):
        self.health = max(0, self.health - amount)
        
    def draw(self, screen):
        x = self.col * TILESIZE
        y = self.row * TILESIZE

        rect = pygame.Rect(x, y, TILESIZE, TILESIZE)
        pygame.draw.rect(screen, PLAYER_COLOR, rect)