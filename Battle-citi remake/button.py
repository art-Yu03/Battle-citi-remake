import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
font_big   = pygame.font.SysFont(None, 72)
font_btn   = pygame.font.SysFont(None, 44)

class Button:
    def __init__(self, x, y, w, h, text):
        self.rect  = pygame.Rect(x, y, w, h)
        self.text  = text
        self.hovered = False

    def draw(self, surface):
        color = (70, 130, 180) if self.hovered else (50, 90, 140)
        pygame.draw.rect(surface, color, self.rect, border_radius=12)
        label = font_btn.render(self.text, True, (255, 255, 255))
        surface.blit(label, (
            self.rect.centerx - label.get_width()  // 2,
            self.rect.centery - label.get_height() // 2
        ))

    def check_hover(self, pos):
        self.hovered = self.rect.collidepoint(pos)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

buttons = [
    Button(300, 220, 200, 55, "Грати"),
    Button(300, 300, 200, 55, "Рекорди"),
    Button(300, 380, 200, 55, "Вийти"),
]

state = "menu"
running = True
while running:
    clock.tick(60)
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if state == "menu" and event.type == pygame.MOUSEBUTTONDOWN:
            if buttons[0].is_clicked(mouse_pos): state = "game"
            if buttons[2].is_clicked(mouse_pos): running = False

        if state == "game":
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                state = "menu"

    if state == "menu":
        screen.fill((15, 15, 25))
        title = font_big.render("Лабіринт", True, (255, 220, 50))
        screen.blit(title, (800//2 - title.get_width()//2, 100))

        for btn in buttons:
            btn.check_hover(mouse_pos)
            btn.draw(screen)

    elif state == "game":
        screen.fill((30, 30, 30))
        msg = font_btn.render("Гра йде... ESC = меню", True, (255,255,255))
        screen.blit(msg, (220, 270))

    pygame.display.flip()

pygame.quit()