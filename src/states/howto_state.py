import pygame
from src.states.base_state import BaseState
from src.core.constants import Colors
from src.core.utils import draw_vertical_gradient, draw_text, soft_panel

class HowToState(BaseState):
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_SPACE):
            self.game.go("menu")

    def draw(self, surf):
        draw_vertical_gradient(surf, Colors.BG_TOP, Colors.BG_BOT)

        # Responsive panel (always fits screen)
        pw = int(self.game.w * 0.70)
        ph = int(self.game.h * 0.70)
        panel = pygame.Rect(0, 0, pw, ph)
        panel.center = (self.game.w // 2, self.game.h // 2)

        soft_panel(surf, panel, radius=22, fill=(0, 0, 0), alpha=130, border=Colors.WHITE, border_alpha=60)

        pad = 34
        title_y = panel.top + pad
        draw_text(surf, "HOW TO PLAY", (panel.left + pad, title_y), self.game.title_font, Colors.WHITE)

        lines = [
            "W/A/S/D  - Move",
            "Mouse    - Aim",
            "LMB      - Shoot",
            "ESC      - Pause",
            "",
            "Powerups:",
            "Green  = Heal (+1 HP)",
            "Cyan   = Rapid fire (6s)",
        ]

        # Layout inside panel
        line_h = 30
        y = title_y + 78
        max_y = panel.bottom - pad - 44  # keep space for footer

        for s in lines:
            if y > max_y:
                break
            color = Colors.GRAY if s else Colors.WHITE
            draw_text(surf, s, (panel.left + pad, y), self.game.font, color)
            y += line_h

        # Footer ALWAYS inside panel
        footer = "Press ESC / Enter to go back"
        draw_text(surf, footer, (panel.left + pad, panel.bottom - pad - 22), self.game.font, Colors.GRAY)
