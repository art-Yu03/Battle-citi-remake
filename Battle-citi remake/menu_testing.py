import pygame
import sys
import os

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Battle City Menu')
clock = pygame.time.Clock()
FPS = 60

# Load background image


background = pygame.image.load(
os.path.join(os.path.dirname(__file__), 'battle_city_remake_title_screen.svg')
)
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 220, 0)
ORANGE = (255, 150, 0)
RED = (220, 70, 70)
DARK = (40, 40, 40)

# Pixel font 
font_big = pygame.font.SysFont('courier', 48, bold=True)
font_small = pygame.font.SysFont('courier', 26, bold=True)


def draw_text(text, font, color, x, y, center=True):
    img = font.render(text, False, color)
    rect = img.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(img, rect)


class PixelButton:
    def __init__(self, text, x, y, w, h, base_color):
        self.text = text
        self.rect = pygame.Rect(x, y, w, h)
        self.base_color = base_color
        self.hover = False
        self.click_anim = 0

    def update(self, mouse_pos):
        self.hover = self.rect.collidepoint(mouse_pos)
        if self.click_anim > 0:
            self.click_anim -= 1

    def draw(self):
        scale = 0
        if self.hover:
            scale = 4
        if self.click_anim > 0:
            scale = -3

        r = self.rect.inflate(scale, scale)
        rect = pygame.Rect(100, 100, 300, 100)
        radius = 40
        # Shadow
        
        

        # Main body
        pygame.draw.rect(screen, self.base_color, r, border_radius=radius)

        # Pixel border
        pygame.draw.rect(screen, WHITE, r, 4, border_radius=radius)

        # Inner lines for pixel style
        

        text_color = WHITE if not self.hover else YELLOW
        draw_text(self.text, font_small, text_color, r.centerx, r.centery)

    def clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.rect.collidepoint(event.pos):
                self.click_anim = 8
                return True
        return False


play_button = PixelButton('PLAY', WIDTH // 2 - 300, 450, 200, 70, ORANGE)
exit_button = PixelButton('EXIT', WIDTH // 2 + 75, 450, 200, 70, RED)


def menu():
    title_y = 120
    title_dir = 1

    while True:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if play_button.clicked(event):
                return 'play'

            if exit_button.clicked(event):
                pygame.quit()
                sys.exit()

        # Update buttons
        play_button.update(mouse_pos)
        exit_button.update(mouse_pos)

        # Small floating title animation
        title_y += 0.15 * title_dir
        if title_y > 128:
            title_dir = -1
        if title_y < 112:
            title_dir = 1

        # Draw background
        screen.blit(background, (0, 0))

        # Dark overlay for readability
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 110))
        screen.blit(overlay, (0, 0))

        # Title
        

        # Buttons
        play_button.draw()
        exit_button.draw()

        # Hint text
        draw_text('Use mouse to choose', font_small, WHITE, WIDTH // 2, 550)

        pygame.display.flip()
        clock.tick(FPS)


choice = menu()
print('Selected:', choice)
