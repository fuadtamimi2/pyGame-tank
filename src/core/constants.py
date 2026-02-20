class Colors:
    BG_TOP = (10, 12, 22)
    BG_BOT = (2, 2, 6)

    WHITE = (240, 240, 240)
    GRAY  = (140, 140, 155)
    DARK  = (18, 18, 24)

    YELLOW = (255, 214, 0)
    CYAN   = (80, 170, 255)
    GREEN  = (70, 220, 140)
    RED    = (240, 70, 70)

    PANEL = (0, 0, 0)
    WALL_FILL = (35, 38, 48)
    WALL_EDGE = (220, 220, 235)


class UI:
    FONT_NAME = "arial"
    FONT_SIZE = 22
    TITLE_SIZE = 56


class GameCfg:
    # window
    W = 900
    H = 600
    FPS = 120

    # arena
    MARGIN = 70
    HUD_TOP = 54
    HUD_BOTTOM = 52
    ARENA_RADIUS = 18

    # tank
    TANK_RADIUS = 18
    TANK_SPEED = 320.0
    TURN_SMOOTH = 18.0
    TURN_SPEED = 8.0

    # bullets
    BULLET_SPEED = 720.0
    BULLET_RADIUS = 4
    BULLET_LIFE = 1.4
    FIRE_COOLDOWN = 0.18

    # enemy
    ENEMY_SPEED = 185.0
    ENEMY_HP = 1
    ENEMY_SPAWN_START = 1.2
    ENEMY_SPAWN_MIN = 0.45
    ENEMY_SPAWN_STEP = 0.03

    # player hp + i-frames
    PLAYER_HP = 3
    HIT_IFRAMES = 0.7

    # powerups
    POWERUP_SPAWN_EVERY = 10.0
    POWERUP_LIFE = 8.0

    # symmetric center “+” walls
    WALL_THICK = 26
    WALL_ARM_LEN = 180
    WALL_GAP = 100
