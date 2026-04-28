import pygame
from pygame.locals import * 
from sys import exit
class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load('TANK.png')
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.speed = 5

    def update(self, keys_pressed, walls):
        # Попробуем двигаться влево
        if keys_pressed[K_a]:
            self.rect.x -= self.speed
            if pygame.sprite.spritecollide(self, walls, False):
                self.rect.x += self.speed  # Вернемся обратно
        
        # Попробуем двигаться вправо
        if keys_pressed[K_d]:
            self.rect.x += self.speed
            if pygame.sprite.spritecollide(self, walls, False):
                self.rect.x -= self.speed  # Вернемся обратно
        
        # Попробуем двигаться вверх
        if keys_pressed[K_w]:
            self.rect.y -= self.speed
            if pygame.sprite.spritecollide(self, walls, False):
                self.rect.y += self.speed  # Вернемся обратно
        
        # Попробуем двигаться вниз
        if keys_pressed[K_s]:
            self.rect.y += self.speed
            if pygame.sprite.spritecollide(self, walls, False):
                self.rect.y -= self.speed  # Вернемся обратно

