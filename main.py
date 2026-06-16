import pygame

from screens.intro import IntroScreen

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hangman - AAA Edition")

clock = pygame.time.Clock()


def run():
    current = IntroScreen()

    while True:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            current.handle_event(event)

        current.update()
        current.draw(screen)

        # 🔁 screen switching system (SAFE)
        if hasattr(current, "next_screen") and current.next_screen:
            current = current.next_screen

        pygame.display.flip()


run()