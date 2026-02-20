import math
import pygame
import os, json


def clamp(x, a, b):
    return a if x < a else b if x > b else x

def lerp(a, b, t):
    return a + (b - a) * t

def smoothstep(t):
    t = clamp(t, 0.0, 1.0)
    return t * t * (3 - 2 * t)

def vec_from_angle(rad):
    return pygame.Vector2(math.cos(rad), math.sin(rad))

def draw_vertical_gradient(surf, top_color, bottom_color):
    w, h = surf.get_size()
    for y in range(h):
        t = y / max(1, h - 1)
        r = int(lerp(top_color[0], bottom_color[0], t))
        g = int(lerp(top_color[1], bottom_color[1], t))
        b = int(lerp(top_color[2], bottom_color[2], t))
        pygame.draw.line(surf, (r, g, b), (0, y), (w, y))

def draw_radial_glow(surf, center, radius, color, alpha=40):
    glow = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
    cx, cy = radius, radius
    for r in range(radius, 0, -6):
        a = int(alpha * (r / radius))
        pygame.draw.circle(glow, (*color, a), (cx, cy), r)
    surf.blit(glow, (center[0] - radius, center[1] - radius), special_flags=pygame.BLEND_PREMULTIPLIED)

def draw_text(surf, text, pos, font, color):
    surf.blit(font.render(text, True, color), pos)

def soft_panel(surf, rect, radius=18, fill=(0,0,0), alpha=140, border=(255,255,255), border_alpha=70):
    panel = pygame.Surface((rect.w, rect.h), pygame.SRCALPHA)
    pygame.draw.rect(panel, (*fill, alpha), (0,0,rect.w,rect.h), border_radius=radius)
    pygame.draw.rect(panel, (*border, border_alpha), (0,0,rect.w,rect.h), 2, border_radius=radius)
    surf.blit(panel, rect.topleft)

def load_json(path, default=None):
    if default is None:
        default = {}
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    if not os.path.exists(path):
        save_json(path, default)
        return dict(default)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_json(path, data):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
