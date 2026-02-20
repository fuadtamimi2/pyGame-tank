import pygame
from src.states.base_state import BaseState
from src.core.constants import Colors
from src.core.utils import draw_vertical_gradient, draw_radial_glow, draw_text, soft_panel

class MenuState(BaseState):
    def on_enter(self):
        self.items = ["PLAY", "SETTINGS", "HOW TO", "QUIT"]
        self.idx = 0
        self.time = 0.0

    def _move(self, d):
        self.idx = (self.idx + d) % len(self.items)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_DOWN, pygame.K_s):
                self._move(+1)
            elif event.key in (pygame.K_UP, pygame.K_w):
                self._move(-1)
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                choice = self.items[self.idx]
                if choice == "PLAY":
                    self.game.go("play")
                elif choice == "SETTINGS":
                    self.game.go("settings")
                elif choice == "HOW TO":
                    self.game.go("howto")
                elif choice == "QUIT":
                    self.game.running = False

    def update(self, dt):
        self.time += dt

    def draw(self, surf):
        draw_vertical_gradient(surf, Colors.BG_TOP, Colors.BG_BOT)
        draw_radial_glow(surf, (self.game.w//2, 110), 280, Colors.CYAN, alpha=28)
        draw_radial_glow(surf, (self.game.w//2, 220), 190, Colors.YELLOW, alpha=18)

        # title
        title = self.game.title_font.render("TANK ARENA", True, Colors.WHITE)
        surf.blit(title, (self.game.w//2 - title.get_width()//2, 60))
        draw_text(surf, "Arcade Arena Shooter", (self.game.w//2 - 120, 130), self.game.font, Colors.GRAY)

        # panel
        panel = pygame.Rect(160, 170, self.game.w - 320, 300)
        soft_panel(surf, panel, radius=22, fill=(0,0,0), alpha=120, border=Colors.WHITE, border_alpha=60)

        # menu items
        cx = self.game.w // 2
        base_y = 230
        gap = 70

        for i, label in enumerate(self.items):
            y = base_y + i * gap
            selected = (i == self.idx)

            col = Colors.WHITE if selected else Colors.GRAY
            size_font = self.game.font
            text = size_font.render(label, True, col)
            surf.blit(text, (cx - text.get_width()//2, y))

            # selection line UNDER the text (clean)
            if selected:
                line_y = y + text.get_height() + 6
                pygame.draw.line(surf, Colors.YELLOW, (cx - 160, line_y), (cx + 160, line_y), 3)

        draw_text(surf, "↑↓ / W S   |   Enter/Space", (self.game.w//2 - 160, 520), self.game.font, Colors.GRAY)
