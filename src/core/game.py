import pygame
from src.core.constants import GameCfg, UI
from src.core.state_machine import StateMachine
from src.states.menu_state import MenuState
from src.states.play_state import PlayState
from src.states.pause_state import PauseState
from src.states.end_state import EndState
from src.states.settings_state import SettingsState
from src.states.howto_state import HowToState

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Tank Arena")

        self.w, self.h = GameCfg.W, GameCfg.H
        self.screen = pygame.display.set_mode((self.w, self.h))
        self.clock = pygame.time.Clock()
        self.running = True

        self.font = pygame.font.SysFont(UI.FONT_NAME, UI.FONT_SIZE)
        self.title_font = pygame.font.SysFont(UI.FONT_NAME, UI.TITLE_SIZE)

        self.sm = StateMachine()

        # route table (state factory)
        self.routes = {
            "menu": lambda data=None: MenuState(self),
            "play": lambda data=None: PlayState(self),
            "pause": lambda data=None: PauseState(self, data or {}),
            "end": lambda data=None: EndState(self, data or {}),
            "settings": lambda data=None: SettingsState(self),
            "howto": lambda data=None: HowToState(self),
        }

        self.go("menu")

    def go(self, name, data=None):
        self.sm.set(self.routes[name](data))

    def run(self):
        last = pygame.time.get_ticks()
        while self.running:
            now = pygame.time.get_ticks()
            dt = (now - last) / 1000.0
            last = now

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                else:
                    self.sm.handle_event(event)

            self.sm.update(dt)
            self.sm.draw(self.screen)
            pygame.display.flip()

            self.clock.tick(GameCfg.FPS)

        pygame.quit()
