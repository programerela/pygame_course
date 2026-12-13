import pygame

class Inventory:
    def __init__(self):
        self.rows = 5
        self.cols = 5
        self.cells = [[None for col in range(self.cols)]for row in range(self.rows)]
        self.open = False
    
    def add_item(self, item_name):
        for row in range(self.rows):
            for col in range(self.cols):
                if self.cells[row][col] is None:
                    self.cells[row][col] = item_name
                    return True
        return False  # Inventory is full
    
    def remove_item(self, row, col):
        self.cells[row][col] = None
        
    def draw(self, screen):
        cell_size = 42
        start_x = 210
        start_y = 100
        font = pygame.font.Font(None, 20)
        
        for row in range(self.rows):
            for col in range(self.cols):
                x = start_x + col * cell_size
                y = start_y + row * cell_size
                rect = pygame.Rect(x, y, cell_size, cell_size)
                pygame.draw.rect(screen, (90, 100, 120), rect, 2) #ivice celija
                
                item = self.cells[row][col]
                if item is not None:
                    text = font.render(item[:2], True, (255, 230, 120))
                    screen.blit(text, (x + 12, y + 12))