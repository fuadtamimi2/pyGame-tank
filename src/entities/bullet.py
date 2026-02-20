import pygame
from src.core.constants import Colors, GameCfg

class Bullet:
    def __init__(self, pos, vel, owner_is_player=True):
        self.pos = pygame.Vector2(pos)
        self.vel = pygame.Vector2(vel)
        self.owner_is_player = owner_is_player
        self.radius = GameCfg.BULLET_RADIUS
        self.life = GameCfg.BULLET_LIFE
        self.dead = False

    def update(self, dt):
        self.pos += self.vel * dt
        self.life -= dt
        if self.life <= 0:
            self.dead = True

    def draw(self, surf, cam=(0,0)):
        x = int(self.pos.x - cam[0])
        y = int(self.pos.y - cam[1])
        c = Colors.YELLOW if self.owner_is_player else Colors.RED
        pygame.draw.circle(surf, c, (x, y), self.radius)
