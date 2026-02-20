import pygame
from src.states.base_state import BaseState
from src.core.constants import Colors
from src.core.utils import draw_vertical_gradient, draw_text, soft_panel
from src.data.highscores_store import load_highscores, save_highscores

class EndState(BaseState):
    def __init__(self, game, data):
        super().__init__(game)
        self.score = int(data.get("score", 0))

    def on_enter(self):
        hs = load_highscores()
        best = int(hs.get("best_score", 0))
        if self.score > best:
            hs["best_score"] = self.score
            save_highscores(hs)
        self.best = int(load_highscores().get("best_score", 0))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.game.go("play")
            elif event.key in (pygame.K_ESCAPE, pygame.K_q):
                self.game.go("menu")

    def draw(self, surf):
        draw_vertical_gradient(surf, Colors.BG_TOP, Colors.BG_BOT)

        panel = pygame.Rect(180, 160, self.game.w - 360, 260)
        soft_panel(surf, panel, radius=22, fill=(0,0,0), alpha=150, border=Colors.WHITE, border_alpha=70)

        draw_text(surf, "GAME OVER", (panel.x + 120, panel.y + 30), self.game.title_font, Colors.WHITE)
        draw_text(surf, f"Score: {self.score}", (panel.x + 150, panel.y + 120), self.game.font, Colors.YELLOW)
        draw_text(surf, f"Best:  {self.best}", (panel.x + 150, panel.y + 155), self.game.font, Colors.CYAN)

        draw_text(surf, "Enter = Retry", (panel.x + 150, panel.y + 200), self.game.font, Colors.GRAY)
        draw_text(surf, "ESC/Q = Menu", (panel.x + 150, panel.y + 230), self.game.font, Colors.GRAY)
