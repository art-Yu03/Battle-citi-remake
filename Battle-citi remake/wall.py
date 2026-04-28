import pygame

class Wall(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color=(150, 75, 0)):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

# Використання

walls = pygame.sprite.Group()

# Створюємо стіни
wall1 = Wall(0, 0, 800, 20)       # верхня стіна
wall2 = Wall(0, 580, 800, 20)     # нижня стіна
wall3 = Wall(0, 0, 20, 600)       # ліва стіна
wall4 = Wall(780, 0, 20, 600)     # права стіна

for wall in [wall1, wall2, wall3, wall4]:
    
    walls.add(wall)

# Кожна стіна: (x, y, ширина, висота)
