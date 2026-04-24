import pygame
import sys
import random

# ── Constants ──────────────────────────────────────────────────────────
SCREEN_W, SCREEN_H = 600, 600
BG_COLOR = (15, 15, 25)
PLAYER_COLOR = (60, 220, 120)
ENEMY_COLOR = (230, 60, 60)
TEXT_COLOR = (240, 240, 240)
WHITE = (255, 255, 255)

FPS = 60
PLAYER_SIZE = 24
PLAYER_SPEED = 5
ENEMY_BASE_SPEED = 3
ENEMY_SPAWN_INTERVAL = 600   # ms
ENEMY_MIN_SIZE, ENEMY_MAX_SIZE = 14, 28
SCORE_FONT_SIZE = 28
OVER_FONT_SIZE = 48
SUB_FONT_SIZE = 24


# ── Helpers ────────────────────────────────────────────────────────────
def _rand_enemy_size():
    return random.randint(ENEMY_MIN_SIZE, ENEMY_MAX_SIZE)


def _spawn_enemy():
    """Return a new enemy rect and vertical speed."""
    size = _rand_enemy_size()
    x = random.randint(0, SCREEN_W - size)
    y = -size
    speed = random.uniform(ENEMY_BASE_SPEED * 0.6, ENEMY_BASE_SPEED * 1.4)
    return pygame.Rect(x, y, size, size), speed


# ── Game class ─────────────────────────────────────────────────────────
class DodgeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
        pygame.display.set_caption("Dodge It!")
        self.clock = pygame.time.Clock()
        self.font_score = pygame.font.SysFont("monospace", SCORE_FONT_SIZE, bold=True)
        self.font_over = pygame.font.SysFont("monospace", OVER_FONT_SIZE, bold=True)
        self.font_sub = pygame.font.SysFont("monospace", SUB_FONT_SIZE)
        self.reset()

    # ── State ────────────────────────────────────────────────────────
    def reset(self):
        self.player = pygame.Rect(
            SCREEN_W // 2 - PLAYER_SIZE // 2,
            SCREEN_H - PLAYER_SIZE - 20,
            PLAYER_SIZE,
            PLAYER_SIZE,
        )
        self.enemies: list[tuple[pygame.Rect, float]] = []
        self.score = 0
        self.dead = False
        self.spawn_timer = 0

    # ── Input ────────────────────────────────────────────────────────
    def _handle_input(self):
        keys = pygame.key.get_pressed()
        move = pygame.Vector2(0, 0)
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            move.x -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            move.x += 1
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            move.y -= 1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            move.y += 1
        self.player.move_ip(move * PLAYER_SPEED)
        # Clamp to screen
        self.player.clamp_ip(pygame.Rect(0, 0, SCREEN_W, SCREEN_H))

    # ── Update ───────────────────────────────────────────────────────
    def _update(self, dt_ms):
        if self.dead:
            return

        self.spawn_timer += dt_ms
        if self.spawn_timer >= ENEMY_SPAWN_INTERVAL:
            self.spawn_timer = 0
            self.enemies.append(_spawn_enemy())

        # Move enemies
        for rect, speed in self.enemies:
            rect.y += speed

        # Remove off-screen enemies & bump score
        self.enemies = [
            (r, s) for r, s in self.enemies if r.bottom < SCREEN_H
        ]
        self.score += len(self.enemies) // 10  # survive-based scoring

        # Collision
        for rect, _ in self.enemies:
            if self.player.colliderect(rect):
                self.dead = True

    # ── Draw ─────────────────────────────────────────────────────────
    def _draw(self):
        self.screen.fill(BG_COLOR)

        # Player
        pygame.draw.rect(self.screen, PLAYER_COLOR, self.player)

        # Enemies
        for rect, _ in self.enemies:
            pygame.draw.rect(self.screen, ENEMY_COLOR, rect)

        # HUD
        score_surf = self.font_score.render(f"Score: {self.score}", True, TEXT_COLOR)
        self.screen.blit(score_surf, (10, 10))

        if self.dead:
            # Semi-transparent overlay
            overlay = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 140))
            self.screen.blit(overlay, (0, 0))

            msg = self.font_over.render("GAME OVER", True, ENEMY_COLOR)
            sub = self.font_sub.render(
                f"Final Score: {self.score}  |  Press R or SPACE to restart",
                True,
                TEXT_COLOR,
            )
            self.screen.blit(
                msg,
                msg.get_rect(
                    center=(SCREEN_W // 2, SCREEN_H // 2 - 30)
                ),
            )
            self.screen.blit(
                sub,
                sub.get_rect(
                    center=(SCREEN_W // 2, SCREEN_H // 2 + 25)
                ),
            )

        pygame.display.flip()

    # ── Run ──────────────────────────────────────────────────────────
    def run(self):
        while True:
            dt_ms = self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if self.dead and event.key in (pygame.K_r, pygame.K_SPACE):
                        self.reset()

            self._handle_input()
            self._update(dt_ms)
            self._draw()


if __name__ == "__main__":
    DodgeGame().run()
