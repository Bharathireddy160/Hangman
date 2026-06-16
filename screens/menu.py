import pygame
import math
import random


class MenuScreen:
    def __init__(self):
        self.next_screen = None

        self.font = pygame.font.SysFont(None, 90)
        self.small = pygame.font.SysFont(None, 40)

        # 🎮 buttons
        self.play_btn = pygame.Rect(300, 280, 200, 60)
        self.settings_btn = pygame.Rect(300, 360, 200, 60)
        self.exit_btn = pygame.Rect(300, 440, 200, 60)

        # 🌌 animation
        self.time = 0
        self.clouds = [[random.randint(0, 800), random.randint(50, 250)] for _ in range(6)]

    # 🎮 EVENTS
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            if self.play_btn.collidepoint(pos):
                from screens.game import GameScreen
                self.next_screen = GameScreen()

            if self.settings_btn.collidepoint(pos):
                from screens.settings import SettingsScreen
                self.next_screen = SettingsScreen()

            if self.exit_btn.collidepoint(pos):
                pygame.quit()
                exit()

    # 🧠 UPDATE
    def update(self):
        self.time += 1

        # ☁️ move clouds
        for c in self.clouds:
            c[0] += 0.5
            if c[0] > 850:
                c[0] = -100
                c[1] = random.randint(50, 250)

    # 🎨 DRAW
    def draw(self, screen):
        # 🌌 sky gradient animation feel
        r = 120 + int(math.sin(self.time * 0.01) * 20)
        screen.fill((r, 180, 255))

        # ☁️ clouds
        for x, y in self.clouds:
            pygame.draw.ellipse(screen, (240, 240, 240), (x, y, 120, 60))

        # 🎮 title
        title = self.font.render("HANGMAN", True, (255, 255, 255))
        screen.blit(title, (240, 120))

        # 🔘 PLAY
        pygame.draw.rect(screen, (70, 130, 255), self.play_btn, border_radius=10)
        screen.blit(self.small.render("PLAY", True, (255, 255, 255)), (365, 295))

        # ⚙️ SETTINGS
        pygame.draw.rect(screen, (100, 100, 100), self.settings_btn, border_radius=10)
        screen.blit(self.small.render("SETTINGS", True, (255, 255, 255)), (335, 375))

        # ❌ EXIT
        pygame.draw.rect(screen, (200, 60, 60), self.exit_btn, border_radius=10)
        screen.blit(self.small.render("EXIT", True, (255, 255, 255)), (365, 455))