import pygame
import random
import math

class GameScreen:
    def __init__(self):
        self.next_screen = None

        self.words = ["python", "pygame", "code", "developer", "hangman"]
        self.level = 0
        self.word = self.words[self.level]

        self.guessed = []
        self.lives = 6
        self.score = 0

        self.state = "PLAYING"

        self.font = pygame.font.SysFont(None, 40)
        self.big = pygame.font.SysFont(None, 80)

        # 🎬 animation
        self.popup_scale = 0.0
        self.shake = 0
        self.flash_alpha = 0

        # 💥 particles
        self.particles = []

        # popup buttons
        self.retry_btn = pygame.Rect(250, 350, 120, 50)
        self.home_btn = pygame.Rect(420, 350, 120, 50)

        from utils.audio import Audio
        self.audio = Audio()

        self.time = 0

    # 🎮 EVENTS
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            if self.state == "PLAYING":
                self.handle_keyboard_click(pos)

            elif self.state == "POPUP":
                self.handle_popup_click(pos)

    # ⌨️ keyboard
    def handle_keyboard_click(self, pos):
        keys = list("abcdefghijklmnopqrstuvwxyz")

        for i, k in enumerate(keys):
            x = 120 + (i % 13) * 50
            y = 400 + (i // 13) * 60
            rect = pygame.Rect(x, y, 40, 40)

            if rect.collidepoint(pos) and k not in self.guessed:

                self.guessed.append(k)

                # 🎯 correct guess
                if k in self.word:
                    self.spawn_particles(x, y)
                    self.audio.click()

                # ❌ wrong guess
                else:
                    self.lives -= 1
                    self.shake = 10
                    self.flash_alpha = 120
                    self.audio.click()

                    if self.lives <= 0:
                        self.state = "POPUP"
                        self.popup_scale = 0.0

    # 💥 PARTICLES
    def spawn_particles(self, x, y):
        for _ in range(10):
            self.particles.append([
                x, y,
                random.randint(-3, 3),
                random.randint(-3, 3),
                random.randint(20, 40)
            ])

    # 💀 POPUP CLICK
    def handle_popup_click(self, pos):
        if self.retry_btn.collidepoint(pos):
            self.retry()

        if self.home_btn.collidepoint(pos):
            self.home()

    # 🔁 ACTIONS
    def retry(self):
        self.guessed = []
        self.lives = 6
        self.state = "PLAYING"

    def home(self):
        from screens.menu import MenuScreen
        self.next_screen = MenuScreen()

    # 🧠 GAME LOGIC
    def update(self):
        self.time += 1

        # 🎬 screen shake decay
        if self.shake > 0:
            self.shake -= 1

        # 🔥 flash decay
        if self.flash_alpha > 0:
            self.flash_alpha -= 5

        # 💥 particles update
        for p in self.particles:
            p[0] += p[2]
            p[1] += p[3]
            p[4] -= 1

        self.particles = [p for p in self.particles if p[4] > 0]

        # 🏆 win logic
        if self.state == "PLAYING":
            if all(c in self.guessed for c in self.word):

                self.score += 10
                self.level += 1

                if self.level < len(self.words):
                    self.word = self.words[self.level]
                    self.guessed = []
                    self.lives = 6
                else:
                    from screens.win import WinScreen
                    self.next_screen = WinScreen()

        # 🎬 popup animation
        if self.state == "POPUP":
            self.popup_scale = min(1.0, self.popup_scale + 0.1)

    # 🎨 DRAW BACKGROUND
    def draw_background(self, screen):
        r = 200 + int(math.sin(self.time * 0.01) * 20)
        g = 220
        b = 255

        screen.fill((r, g, b))

    # 🎮 DRAW GAME
    def draw(self, screen):

        # 🎬 shake effect
        offset_x = random.randint(-self.shake, self.shake)
        offset_y = random.randint(-self.shake, self.shake)

        surface = pygame.Surface((800, 600))
        self.draw_background(surface)

        # word
        display = " ".join([c if c in self.guessed else "_" for c in self.word])
        text = self.big.render(display, True, (0, 0, 0))
        surface.blit(text, (250, 100))

        # info
        info = self.font.render(f"Lives: {self.lives}  Score: {self.score}", True, (0, 0, 0))
        surface.blit(info, (20, 20))

        # keyboard
        self.draw_keyboard(surface)

        # particles
        for p in self.particles:
            pygame.draw.circle(surface, (255, 255, 255), (int(p[0]), int(p[1])), 3)

        # flash effect
        if self.flash_alpha > 0:
            flash = pygame.Surface((800, 600))
            flash.set_alpha(self.flash_alpha)
            flash.fill((255, 0, 0))
            surface.blit(flash, (0, 0))

        # popup
        if self.state == "POPUP":
            self.draw_popup(surface)

        screen.blit(surface, (offset_x, offset_y))

    # ⌨️ keyboard UI
    def draw_keyboard(self, screen):
        keys = list("abcdefghijklmnopqrstuvwxyz")

        for i, k in enumerate(keys):
            x = 120 + (i % 13) * 50
            y = 400 + (i // 13) * 60

            rect = pygame.Rect(x, y, 40, 40)

            if k in self.guessed:
                color = (150, 150, 150)
            else:
                color = (100, 180, 255)

            pygame.draw.rect(screen, color, rect, border_radius=5)

            txt = self.font.render(k, True, (0, 0, 0))
            screen.blit(txt, (x + 10, y + 5))

    # 💀 POPUP (animated)
    def draw_popup(self, screen):

        scale = self.popup_scale

        overlay = pygame.Surface((800, 600))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        w, h = int(400 * scale), int(250 * scale)
        x, y = 400 - w // 2, 300 - h // 2

        box = pygame.Rect(x, y, w, h)
        pygame.draw.rect(screen, (255, 255, 255), box, border_radius=10)

        msg = self.font.render("Game Over", True, (0, 0, 0))
        screen.blit(msg, (x + 120, y + 40))

        if scale > 0.8:
            pygame.draw.rect(screen, (0, 200, 0), self.retry_btn)
            pygame.draw.rect(screen, (200, 0, 0), self.home_btn)

            screen.blit(self.font.render("Retry", True, (255, 255, 255)), (260, 360))
            screen.blit(self.font.render("Home", True, (255, 255, 255)), (440, 360))