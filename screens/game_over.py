import pygame

class GameOverScreen:
    def __init__(self, word):
        self.next_screen = None
        self.word = word

        self.font = pygame.font.SysFont(None, 80)
        self.small = pygame.font.SysFont(None, 40)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            from screens.menu import MenuScreen
            self.next_screen = MenuScreen()

    def update(self):
        pass

    def draw(self, screen):
        screen.fill((255, 200, 200))

        title = self.font.render("GAME OVER", True, (200, 0, 0))
        screen.blit(title, (180, 150))

        word_text = self.small.render(f"Correct word: {self.word}", True, (0, 0, 0))
        screen.blit(word_text, (220, 300))

        hint = self.small.render("Press any key to retry", True, (50, 50, 50))
        screen.blit(hint, (240, 360))