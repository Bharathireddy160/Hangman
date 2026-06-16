import pygame

class WinScreen:
    def __init__(self):
        self.next_screen = None
        self.font = pygame.font.SysFont(None, 90)

        self.scale = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            from screens.menu import MenuScreen
            self.next_screen = MenuScreen()

    def update(self):
        if self.scale < 1:
            self.scale += 0.02

    def draw(self, screen):
        screen.fill((180, 255, 180))

        text = self.font.render("YOU WIN!", True, (0, 120, 0))

        scaled = pygame.transform.scale(
            text,
            (int(text.get_width() * self.scale),
             int(text.get_height() * self.scale))
        )

        screen.blit(scaled, (250, 200))