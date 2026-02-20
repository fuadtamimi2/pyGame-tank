import random
import pygame
from src.core.constants import GameCfg

def rand_point_in_arena(arena: pygame.Rect, margin=60):
    x = random.randint(arena.left + margin, arena.right - margin)
    y = random.randint(arena.top + margin, arena.bottom - margin)
    return pygame.Vector2(x, y)

def enemy_spawn_interval(score):
    # gets slightly faster over time
    steps = int(score // 10)
    return max(GameCfg.ENEMY_SPAWN_MIN, GameCfg.ENEMY_SPAWN_START - steps * GameCfg.ENEMY_SPAWN_STEP)

def pick_powerup_kind():
    return "heal" if random.random() < 0.5 else "rapid"
