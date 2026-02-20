import pygame
from src.core.utils import clamp

def clamp_to_arena(pos, arena_rect, radius):
    pos.x = clamp(pos.x, arena_rect.left + radius, arena_rect.right - radius)
    pos.y = clamp(pos.y, arena_rect.top + radius, arena_rect.bottom - radius)

def circle_rect_collide(cpos, r, rect: pygame.Rect):
    cx = clamp(cpos.x, rect.left, rect.right)
    cy = clamp(cpos.y, rect.top, rect.bottom)
    dx = cpos.x - cx
    dy = cpos.y - cy
    return (dx*dx + dy*dy) <= r*r

def push_circle_out_of_rect(cpos, r, rect: pygame.Rect):
    # minimal push along one axis (stable)
    left = abs((rect.left - r) - cpos.x)
    right = abs((rect.right + r) - cpos.x)
    top = abs((rect.top - r) - cpos.y)
    bottom = abs((rect.bottom + r) - cpos.y)

    m = min(left, right, top, bottom)
    if m == left: cpos.x = rect.left - r
    elif m == right: cpos.x = rect.right + r
    elif m == top: cpos.y = rect.top - r
    else: cpos.y = rect.bottom + r

def bullet_hits_wall(bpos, r, wall_rect):
    return circle_rect_collide(bpos, r, wall_rect)
