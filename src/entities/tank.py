import math
import pygame
from src.core.constants import Colors, GameCfg
from src.core.utils import vec_from_angle


class Tank:
    def __init__(self, pos, color, is_player=False):
        self.pos = pygame.Vector2(pos)
        self.color = color
        self.is_player = is_player
        self.radius = GameCfg.TANK_RADIUS

        self.vel = pygame.Vector2(0, 0)
        self.angle = 0.0

        self.fire_cd = 0.0
        self.hit_cd = 0.0
        self.hp = GameCfg.PLAYER_HP if is_player else 1

    def forward(self):
        return vec_from_angle(self.angle)

    def update_player(self, dt, keys, mouse_pos):
        move = pygame.Vector2(0, 0)
        if keys[pygame.K_w]: move.y -= 1
        if keys[pygame.K_s]: move.y += 1
        if keys[pygame.K_a]: move.x -= 1
        if keys[pygame.K_d]: move.x += 1
        if move.length_squared() > 0:
            move = move.normalize()

        self.vel = move * GameCfg.TANK_SPEED

        v = pygame.Vector2(mouse_pos) - self.pos
        if v.length_squared() > 1:
            target = math.atan2(v.y, v.x)
            diff = (target - self.angle + math.pi) % (2 * math.pi) - math.pi
            self.angle += diff * min(1.0, dt * GameCfg.TURN_SPEED)

        self.fire_cd = max(0.0, self.fire_cd - dt)
        self.hit_cd = max(0.0, self.hit_cd - dt)

    def update_enemy(self, dt, target_pos):
        dirv = (target_pos - self.pos)
        dirn = dirv.normalize() if dirv.length_squared() > 1 else pygame.Vector2(0, 0)
        self.vel = dirn * GameCfg.ENEMY_SPEED
        self.pos += self.vel * dt

        if dirv.length_squared() > 1:
            self.angle = math.atan2(dirv.y, dirv.x)

        self.fire_cd = max(0.0, self.fire_cd - dt)

    def draw(self, surf, cam=(0, 0)):
        x = int(self.pos.x - cam[0])
        y = int(self.pos.y - cam[1])

        pygame.draw.circle(surf, self.color, (x, y), self.radius)
        pygame.draw.circle(surf, (0, 0, 0), (x, y), self.radius, 2)

        f = self.forward()
        p1 = (x + int(f.x * 10), y + int(f.y * 10))
        p2 = (x + int(f.x * (self.radius + 18)), y + int(f.y * (self.radius + 18)))
        pygame.draw.line(surf, (235, 235, 235), p1, p2, 6)
        pygame.draw.line(surf, (0, 0, 0), p1, p2, 2)

        if self.is_player:
            for i in range(self.hp):
                pygame.draw.circle(surf, Colors.GREEN, (x - 18 + i * 18, y + 30), 5)
