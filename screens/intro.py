import pygame
from screens.loading import LoadingScreen

class IntroScreen:
    def __init__(self):
        self.timer = 0
        self.alpha = 0
        self.next_screen = None

        self.font = pygame.font.SysFont(None, 80)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            self.next_screen = LoadingScreen()

    def update(self):
        self.timer += 1
        self.alpha = min(255, self.alpha + 3)

        if self.timer > 180:
            self.next_screen = LoadingScreen()

    def draw(self, screen):
        screen.fill((0, 0, 0))

        text = self.font.render("HANG MAN", True, (255, 255, 255))
        text.set_alpha(self.alpha)

        screen.blit(text, (240, 260))