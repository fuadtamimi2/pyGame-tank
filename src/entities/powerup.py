import pygame
from src.core.constants import Colors, GameCfg

class PowerUp:
    def __init__(self, pos, kind):
        self.pos = pygame.Vector2(pos)
        self.kind = kind  # "heal" or "rapid"
        self.r = 14
        self.life = GameCfg.POWERUP_LIFE
        self.dead = False

    def update(self, dt):
        self.life -= dt
        if self.life <= 0:
            self.dead = True

    def draw(self, surf, cam=(0,0)):
        x = int(self.pos.x - cam[0])
        y = int(self.pos.y - cam[1])
        color = Colors.GREEN if self.kind == "heal" else Colors.CYAN
        pygame.draw.circle(surf, color, (x,y), self.r)
        pygame.draw.circle(surf, Colors.DARK, (x,y), self.r, 2)
