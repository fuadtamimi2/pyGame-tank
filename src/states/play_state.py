import pygame, random
from src.states.base_state import BaseState
from src.core.constants import Colors, GameCfg
from src.core.utils import draw_vertical_gradient, draw_radial_glow, draw_text
from src.entities.tank import Tank
from src.entities.bullet import Bullet
from src.entities.wall import Wall
from src.entities.powerup import PowerUp
from src.systems.collision import clamp_to_arena, circle_rect_collide, push_circle_out_of_rect, bullet_hits_wall
from src.systems.spawner import rand_point_in_arena, enemy_spawn_interval, pick_powerup_kind
from src.data.highscores_store import load_highscores


class PlayState(BaseState):
    def on_enter(self):
        self.score = 0.0
        self.shake = 0.0

        self.arena = pygame.Rect(
            GameCfg.MARGIN, GameCfg.MARGIN + 40,
            self.game.w - 2 * GameCfg.MARGIN,
            self.game.h - 2 * GameCfg.MARGIN - 80
        )

        self.player = Tank(self.arena.center, Colors.YELLOW, is_player=True)
        self.enemies = []
        self.bullets = []
        self.walls = self._make_walls()
        self.powerups = []

        self.spawn_t = 0.0
        self.power_t = 0.0
        self.rapid_t = 0.0

        self.best = int(load_highscores().get("best_score", 0))
        pygame.mouse.set_visible(False)

    def on_exit(self):
        pygame.mouse.set_visible(True)

    def _make_walls(self):
        w = []
        a = self.arena
        cx, cy = a.center

        t = GameCfg.WALL_THICK  # thickness
        arm = GameCfg.WALL_ARM_LEN  # half length of each arm
        gap = GameCfg.WALL_GAP  # gap around the center

        # keep everything inside arena with padding so rounded corners never clip
        pad = 18
        max_arm_x = (a.width // 2) - (gap // 2) - pad
        max_arm_y = (a.height // 2) - (gap // 2) - pad
        arm_x = max(40, min(arm, max_arm_x))
        arm_y = max(40, min(arm, max_arm_y))

        # horizontal left/right (same y, same size)
        left_x = cx - gap // 2 - arm_x
        right_x = cx + gap // 2
        y = cy - t // 2
        w.append(Wall((left_x, y, arm_x, t)))
        w.append(Wall((right_x, y, arm_x, t)))

        # vertical top/bottom (same x, same size)
        x = cx - t // 2
        top_y = cy - gap // 2 - arm_y
        bot_y = cy + gap // 2
        w.append(Wall((x, top_y, t, arm_y)))
        w.append(Wall((x, bot_y, t, arm_y)))

        return w

    def _camera(self):
        if self.shake <= 0:
            return (0, 0)
        return (
            random.randint(-int(self.shake), int(self.shake)),
            random.randint(-int(self.shake), int(self.shake)),
        )

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.go("pause", {"play_snapshot": self.draw})
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._try_fire()

    def _try_fire(self):
        cd = GameCfg.FIRE_COOLDOWN * (0.55 if self.rapid_t > 0 else 1.0)
        if self.player.fire_cd > 0:
            return
        self.player.fire_cd = cd

        dirv = pygame.Vector2(pygame.mouse.get_pos()) - self.player.pos
        if dirv.length_squared() < 2:
            return
        dirn = dirv.normalize()
        vel = dirn * GameCfg.BULLET_SPEED
        self.bullets.append(Bullet(self.player.pos + dirn * (self.player.radius + 10), vel, owner_is_player=True))
        self.shake = max(self.shake, 3)

    def update(self, dt):
        self.score += dt
        self.shake = max(0.0, self.shake - 40 * dt)

        if self.rapid_t > 0:
            self.rapid_t = max(0.0, self.rapid_t - dt)

        keys = pygame.key.get_pressed()
        self.player.update_player(dt, keys, pygame.mouse.get_pos())

        # ✅ MOVE PLAYER ONCE (axis separated)
        dx = self.player.vel.x * dt
        dy = self.player.vel.y * dt

        # X
        self.player.pos.x += dx
        clamp_to_arena(self.player.pos, self.arena, self.player.radius)
        for w in self.walls:
            if circle_rect_collide(self.player.pos, self.player.radius, w.rect):
                push_circle_out_of_rect(self.player.pos, self.player.radius, w.rect)
                self.player.vel.x = 0

        # Y
        self.player.pos.y += dy
        clamp_to_arena(self.player.pos, self.arena, self.player.radius)
        for w in self.walls:
            if circle_rect_collide(self.player.pos, self.player.radius, w.rect):
                push_circle_out_of_rect(self.player.pos, self.player.radius, w.rect)
                self.player.vel.y = 0

        # spawn enemies
        self.spawn_t += dt
        interval = enemy_spawn_interval(self.score)
        if self.spawn_t >= interval:
            self.spawn_t = 0.0
            p = rand_point_in_arena(self.arena, margin=60)
            if (p - self.player.pos).length() < 260:
                p = rand_point_in_arena(self.arena, margin=60)
            self.enemies.append(Tank(p, Colors.RED, is_player=False))

        # spawn powerups
        self.power_t += dt
        if self.power_t >= GameCfg.POWERUP_SPAWN_EVERY:
            self.power_t = 0.0
            p = rand_point_in_arena(self.arena, margin=80)
            self.powerups.append(PowerUp(p, pick_powerup_kind()))

        # enemies update
        for e in self.enemies:
            e.update_enemy(dt, self.player.pos)
            clamp_to_arena(e.pos, self.arena, e.radius)
            for w in self.walls:
                if circle_rect_collide(e.pos, e.radius, w.rect):
                    push_circle_out_of_rect(e.pos, e.radius, w.rect)

        # bullets
        for b in self.bullets:
            b.update(dt)
            if not self.arena.collidepoint(b.pos.x, b.pos.y):
                b.dead = True
                continue
            for w in self.walls:
                if bullet_hits_wall(b.pos, b.radius, w.rect):
                    b.dead = True
                    break

        # bullet hits enemy
        for b in self.bullets:
            if b.dead or not b.owner_is_player:
                continue
            for e in self.enemies:
                if (e.pos - b.pos).length_squared() <= (e.radius + b.radius) ** 2:
                    e.hp -= 1
                    b.dead = True
                    self.shake = max(self.shake, 8)
                    break

        # enemy hits player (i-frames)
        for e in self.enemies:
            if (e.pos - self.player.pos).length() <= (e.radius + self.player.radius - 2):
                if self.player.hit_cd <= 0:
                    self.player.hp -= 1
                    self.player.hit_cd = GameCfg.HIT_IFRAMES
                    self.shake = max(self.shake, 12)
                    d = (e.pos - self.player.pos)
                    if d.length_squared() > 1:
                        e.pos += d.normalize() * 35
                    if self.player.hp <= 0:
                        self.game.go("end", {"score": int(self.score)})
                        return

        # powerup pickup
        for p in self.powerups:
            p.update(dt)
            if (p.pos - self.player.pos).length() <= (p.r + self.player.radius):
                if p.kind == "heal":
                    self.player.hp = min(5, self.player.hp + 1)
                else:
                    self.rapid_t = 6.0
                p.dead = True

        # cleanup
        self.enemies = [e for e in self.enemies if e.hp > 0]
        self.bullets = [b for b in self.bullets if not b.dead]
        self.powerups = [p for p in self.powerups if not p.dead]

    def draw(self, surf):
        cam = self._camera()

        draw_vertical_gradient(surf, Colors.BG_TOP, Colors.BG_BOT)
        draw_radial_glow(surf, self.arena.center, 320, Colors.CYAN, alpha=35)

        pygame.draw.rect(surf, (20, 22, 30), self.arena, border_radius=18)
        pygame.draw.rect(surf, (255, 255, 255), self.arena, 2, border_radius=18)

        # grid
        step = 40
        for x in range(self.arena.left, self.arena.right, step):
            pygame.draw.line(surf, (255, 255, 255), (x - cam[0], self.arena.top - cam[1]), (x - cam[0], self.arena.bottom - cam[1]), 1)
        for y in range(self.arena.top, self.arena.bottom, step):
            pygame.draw.line(surf, (255, 255, 255), (self.arena.left - cam[0], y - cam[1]), (self.arena.right - cam[0], y - cam[1]), 1)

        for w in self.walls: w.draw(surf, cam)
        for p in self.powerups: p.draw(surf, cam)
        for b in self.bullets: b.draw(surf, cam)
        for e in self.enemies: e.draw(surf, cam)
        self.player.draw(surf, cam)

        # crosshair
        mx, my = pygame.mouse.get_pos()
        pygame.draw.circle(surf, Colors.YELLOW, (mx, my), 10, 2)
        pygame.draw.line(surf, Colors.YELLOW, (mx - 14, my), (mx - 6, my), 2)
        pygame.draw.line(surf, Colors.YELLOW, (mx + 6, my), (mx + 14, my), 2)
        pygame.draw.line(surf, Colors.YELLOW, (mx, my - 14), (mx, my - 6), 2)
        pygame.draw.line(surf, Colors.YELLOW, (mx, my + 6), (mx, my + 14), 2)

        draw_text(surf, f"Score: {int(self.score)}", (20, 14), self.game.font, Colors.WHITE)
        draw_text(surf, f"Best:  {self.best}", (20, 44), self.game.font, Colors.GRAY)
        if self.rapid_t > 0:
            draw_text(surf, f"Rapid Fire: {self.rapid_t:.1f}s", (20, 74), self.game.font, Colors.CYAN)
        draw_text(surf, "ESC = Pause", (self.game.w - 150, 14), self.game.font, Colors.GRAY)
