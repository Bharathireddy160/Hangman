import pygame

class SettingsScreen:
    def __init__(self):
        self.next_screen = None

        self.font = pygame.font.SysFont(None, 50)
        self.small = pygame.font.SysFont(None, 35)

        # ⚙️ settings values
        self.volume = 50
        self.fullscreen = False

        # 🔘 buttons
        self.back_btn = pygame.Rect(50, 500, 120, 50)

        # slider
        self.slider_rect = pygame.Rect(250, 200, 300, 10)
        self.dragging = False

    # 🎮 EVENTS
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            # back button
            if self.back_btn.collidepoint(pos):
                from screens.menu import MenuScreen
                self.next_screen = MenuScreen()

            # slider drag start
            if self.slider_rect.collidepoint(pos):
                self.dragging = True

            # fullscreen toggle (click text area)
            if pygame.Rect(250, 320, 300, 50).collidepoint(pos):
                self.fullscreen = not self.fullscreen

        if event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False

        if event.type == pygame.MOUSEMOTION and self.dragging:
            x = event.pos[0]
            self.volume = max(0, min(100, int((x - 250) / 3)))

    # 🧠 UPDATE
    def update(self):
        pass

    # 🎨 DRAW UI
    def draw(self, screen):
        screen.fill((25, 25, 35))

        # title
        title = self.font.render("SETTINGS", True, (255, 255, 255))
        screen.blit(title, (300, 50))

        # 🎚 volume text
        vol_text = self.small.render(f"Volume: {self.volume}", True, (200, 200, 200))
        screen.blit(vol_text, (250, 150))

        # slider bar
        pygame.draw.rect(screen, (80, 80, 80), self.slider_rect)
        fill = pygame.Rect(250, 200, 3 * self.volume, 10)
        pygame.draw.rect(screen, (100, 180, 255), fill)

        # 🖥 fullscreen toggle
        fs_text = "Fullscreen: ON" if self.fullscreen else "Fullscreen: OFF"
        fs = self.small.render(fs_text, True, (200, 200, 200))
        screen.blit(fs, (250, 320))

        fs_box = pygame.Rect(250, 320, 300, 50)
        pygame.draw.rect(screen, (60, 60, 90), fs_box, 2)

        # 🔙 back button
        pygame.draw.rect(screen, (200, 60, 60), self.back_btn)
        back_text = self.small.render("BACK", True, (255, 255, 255))
        screen.blit(back_text, (75, 515))