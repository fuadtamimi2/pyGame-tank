import pygame
from src.core.constants import Colors

class Wall:
    def __init__(self, rect):
        self.rect = pygame.Rect(rect)

    def draw(self, surf, cam=(0,0)):
        r = self.rect.move(-cam[0], -cam[1])
        pygame.draw.rect(surf, Colors.WALL_FILL, r, border_radius=12)
        pygame.draw.rect(surf, Colors.WALL_EDGE, r, 2, border_radius=12)
