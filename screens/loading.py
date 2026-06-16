import pygame
import random
from screens.menu import MenuScreen

class LoadingScreen:
    def __init__(self):
        self.progress = 0
        self.timer = 0
        self.next_screen = None

        self.font = pygame.font.SysFont(None, 40)

    def handle_event(self, event):
        pass

    def update(self):
        self.timer += 1

        # fake loading progress
        if self.progress < 100:
            self.progress += random.randint(1, 3)

        if self.progress >= 100:
            self.progress = 100
            self.timer += 1

        if self.timer > 120:
            self.next_screen = MenuScreen()

    def draw(self, screen):
        screen.fill((15, 15, 25))

        title = self.font.render("Loading Game...", True, (200, 200, 200))
        screen.blit(title, (280, 200))

        # progress bar
        pygame.draw.rect(screen, (50, 50, 50), (200, 300, 400, 30))
        pygame.draw.rect(screen, (80, 180, 255), (200, 300, 4 * self.progress, 30))

        percent = self.font.render(f"{self.progress}%", True, (255, 255, 255))
        screen.blit(percent, (380, 340))