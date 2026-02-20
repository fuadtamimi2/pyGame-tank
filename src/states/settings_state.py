import pygame
from src.states.base_state import BaseState
from src.core.constants import Colors
from src.core.utils import draw_vertical_gradient, draw_text, soft_panel, clamp
from src.data.settings_store import load_settings, save_settings

class SettingsState(BaseState):
    def on_enter(self):
        self.s = load_settings()
        self.items = ["PLAYER SPEED", "ENEMY SPEED", "SPAWN START", "SPAWN MIN", "BACK"]
        self.idx = 0

    def _move(self, d):
        self.idx = (self.idx + d) % len(self.items)

    def _change(self, d):
        name = self.items[self.idx]
        if name == "PLAYER SPEED":
            self.s["player_speed"] = clamp(self.s["player_speed"] + d * 20, 200, 520)
        elif name == "ENEMY SPEED":
            self.s["enemy_speed"] = clamp(self.s["enemy_speed"] + d * 15, 120, 320)
        elif name == "SPAWN START":
            self.s["spawn_start"] = clamp(self.s["spawn_start"] + d * 0.1, 0.6, 2.5)
        elif name == "SPAWN MIN":
            self.s["spawn_min"] = clamp(self.s["spawn_min"] + d * 0.05, 0.2, 1.5)
        save_settings(self.s)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_DOWN, pygame.K_s):
                self._move(+1)
            elif event.key in (pygame.K_UP, pygame.K_w):
                self._move(-1)
            elif event.key in (pygame.K_LEFT, pygame.K_a):
                self._change(-1)
            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                self._change(+1)
            elif event.key == pygame.K_ESCAPE:
                self.game.go("menu")
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                if self.items[self.idx] == "BACK":
                    self.game.go("menu")

    def draw(self, surf):
        draw_vertical_gradient(surf, Colors.BG_TOP, Colors.BG_BOT)

        # Responsive panel
        pw = int(self.game.w * 0.70)
        ph = int(self.game.h * 0.62)
        panel = pygame.Rect(0, 0, pw, ph)
        panel.center = (self.game.w // 2, self.game.h // 2)

        soft_panel(surf, panel, radius=22, fill=(0, 0, 0), alpha=130, border=Colors.WHITE, border_alpha=60)

        pad = 34
        draw_text(surf, "SETTINGS", (panel.left + pad, panel.top + pad), self.game.title_font, Colors.WHITE)

        def value_for(label):
            if label == "PLAYER SPEED": return f'{self.s["player_speed"]:.0f}'
            if label == "ENEMY SPEED": return f'{self.s["enemy_speed"]:.0f}'
            if label == "SPAWN START": return f'{self.s["spawn_start"]:.2f}s'
            if label == "SPAWN MIN": return f'{self.s["spawn_min"]:.2f}s'
            return ""

        # List layout locked inside panel
        start_y = panel.top + pad + 92
        row_h = 52
        footer_h = 44
        max_rows_area_bottom = panel.bottom - pad - footer_h

        y = start_y
        for i, label in enumerate(self.items):
            if y + 30 > max_rows_area_bottom:
                break

            sel = (i == self.idx)
            col = Colors.WHITE if sel else Colors.GRAY

            draw_text(surf, label, (panel.left + pad + 6, y), self.game.font, col)

            v = value_for(label)
            if v:
                draw_text(
                    surf, v,
                    (panel.right - pad - 110, y),
                    self.game.font,
                    Colors.CYAN if sel else Colors.GRAY
                )

            if sel:
                pygame.draw.line(
                    surf, Colors.YELLOW,
                    (panel.left + pad, y + 28),
                    (panel.right - pad, y + 28),
                    2
                )

            y += row_h

        draw_text(
            surf,
            "↑↓ select | ←→ change | ESC back",
            (panel.left + pad, panel.bottom - pad - 22),
            self.game.font,
            Colors.GRAY
        )
