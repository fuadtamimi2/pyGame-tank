import pygame
from src.states.base_state import BaseState
from src.core.constants import Colors
from src.core.utils import draw_text, soft_panel

class PauseState(BaseState):
    def __init__(self, game, data):
        super().__init__(game)
        self.play_snapshot = data.get("play_snapshot")

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.game.go("play")
            elif event.key == pygame.K_q:
                self.game.go("menu")

    def draw(self, surf):
        if self.play_snapshot:
            self.play_snapshot(surf)

        panel = pygame.Rect(260, 210, self.game.w - 520, 180)
        soft_panel(surf, panel, radius=22, fill=(0,0,0), alpha=180, border=Colors.WHITE, border_alpha=80)

        draw_text(surf, "PAUSED", (panel.x + 90, panel.y + 30), self.game.title_font, Colors.WHITE)
        draw_text(surf, "ESC = Resume", (panel.x + 90, panel.y + 100), self.game.font, Colors.GRAY)
        draw_text(surf, "Q   = Menu", (panel.x + 90, panel.y + 130), self.game.font, Colors.GRAY)
