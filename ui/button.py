import pygame

class Button:
    def __init__(self, x, y, w, h, text):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = pygame.font.SysFont(None, 45)

        self.base_color = (70, 130, 255)
        self.hover_color = (120, 170, 255)

    def is_hovered(self):
        return self.rect.collidepoint(pygame.mouse.get_pos())

    def draw(self, screen):
        color = self.hover_color if self.is_hovered() else self.base_color

        pygame.draw.rect(screen, color, self.rect, border_radius=10)

        text = self.font.render(self.text, True, (255, 255, 255))
        screen.blit(text, (self.rect.x + 40, self.rect.y + 12))

    def clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and self.is_hovered()