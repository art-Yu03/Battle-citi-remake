from pygame import *
from random import randint
from sys import exit
from player import Player
import pygame
from wall import Wall
from menu_testing import menu

choice = menu()
if choice == 'play':
    pygame.init()
    screen = display.set_mode((800, 600))
    Clock = time.Clock()
    delta_time = 0.1
    player = Player(400, 500)  # Создаем экземпляр игрока
    all_sprites = pygame.sprite.Group()
    all_sprites.add(player)  # Добавляем игрока в группу спрайтов
    walls = pygame.sprite.Group()
    # Створюємо стіни
    walls_data = [
        # Зовнішні стіни
        (0,   0,   800, 20),
        (0,   580, 800, 20),
        (0,   0,   20,  600),
        (780, 0,   20,  600),

        # Внутрішні стіни
        (100, 100, 300, 20),
        (500, 100, 20,  160),
        (100, 180, 20,  180),
        (200, 280, 220, 20),
        (500, 280, 20,  140),
        (300, 340, 180, 20),
        (600, 200, 20,  200),
        (200, 420, 280, 20),
        (580, 400, 20,  80),
    ]
    for x, y, width, height in walls_data:
        wall = Wall(x, y, width, height)
        all_sprites.add(wall)
        walls.add(wall)
      
    while True:
        keys_pressed = key.get_pressed()  # Получаем нажатые клавиши
        if keys_pressed[K_ESCAPE]:
            exit()
        
        screen.fill((0, 0, 0))  # Очищаем экран
        
        player.update(keys_pressed, walls)  # Обновляем игрока с проверкой столкновений
        all_sprites.draw(screen)  # Рисуем спрайты
        
        for e in event.get():
            if e.type == QUIT:
                exit()
        pygame.display.update()
        delta_time = Clock.tick(60) / 1000.0
        delta_time = max(0.01, min(delta_time, 0.1))
        
        
        

pygame.quit()

walls = pygame.sprite.Group()
# Створюємо стіни
walls_data = [
    # Зовнішні стіни
    (0,   0,   800, 20),
    (0,   580, 800, 20),
    (0,   0,   20,  600),
    (780, 0,   20,  600),

    # Внутрішні стіни
    (100, 100, 300, 20),
    (500, 100, 20,  160),
    (100, 180, 20,  180),
    (200, 280, 220, 20),
    (500, 280, 20,  140),
    (300, 340, 180, 20),
    (600, 200, 20,  200),
    (200, 420, 280, 20),
    (580, 400, 20,  80),
]
for x, y, width, height in walls_data:
    wall = Wall(x, y, width, height)
    all_sprites.add(wall)
    walls.add(wall)
  

    
    

pygame.quit()