import math
import random
import pygame
import ui
from settings import (
    WIDTH, HEIGHT, BG, PANEL, TEXT, MUTED, ACCENT, BALL_COLOR,
    BRICK_COLORS, DIFFICULTIES,
    PADDLE_H, PADDLE_Y, PADDLE_SPEED, BALL_SIZE,
    COLS, BRICK_GAP, BRICK_H, BRICK_TOP, BRICK_SIDE, BRICK_W
)

# ==================================================================
# edited by parker
# changing to update the leaderboard
# ==================================================================
def report_result(board, score):
    import sys
    if sys.platform == "emscripten":
        import platform
        platform.window.arcadeResult(board, int(score))


def clamp(v, lo, hi):
    return max(lo, min(hi, v))

class BreakoutGame:
    def __init__(self, difficulty, selected_lives):
        self.difficulty = difficulty
        self.cfg = DIFFICULTIES[difficulty]
        self.selected_lives = selected_lives
        self.lives = selected_lives
        self.score = 0
        self.running = False
        self.paused = False
        self.won = False
        self.lost = False

        self.paddle = pygame.Rect(
            (WIDTH - self.cfg["paddle_width"]) // 2,
            PADDLE_Y,
            self.cfg["paddle_width"],
            PADDLE_H
        )

        self.bricks = self._make_bricks()
        self.ball, self.vx, self.vy = self._reset_ball()

    def _make_bricks(self):
        bricks = []
        rows = self.cfg["rows"]
        for row in range(rows):
            for col in range(COLS):
                x = BRICK_SIDE + col * (BRICK_W + BRICK_GAP)
                y = BRICK_TOP + row * (BRICK_H + BRICK_GAP)
                bricks.append({
                    "rect": pygame.Rect(x, y, BRICK_W, BRICK_H),
                    "color": BRICK_COLORS[row % len(BRICK_COLORS)],
                    "points": (rows - row) * 10,
                })
        return bricks

    def _reset_ball(self):
        ball = pygame.Rect(0, 0, BALL_SIZE, BALL_SIZE)
        ball.midbottom = (self.paddle.centerx, self.paddle.top - 8)
        angle = random.choice([-55, -48, -42, 42, 48, 55])
        rad = math.radians(angle)
        speed = self.cfg["ball_speed"]
        return ball, speed * math.sin(rad), -abs(speed * math.cos(rad))

    def _bounce_from_paddle(self):
        offset = (self.ball.centerx - self.paddle.centerx) / (self.paddle.width / 2)
        offset = clamp(offset, -1.0, 1.0)
        speed = min(math.hypot(self.vx, self.vy) + 8, self.cfg["max_speed"])
        angle = offset * math.radians(65)
        self.vx = speed * math.sin(angle)
        self.vy = -abs(speed * math.cos(angle))

    def launch(self):
        if not self.paused and not self.won and not self.lost:
            self.running = True

    def toggle_pause(self):
        if not self.won and not self.lost:
            self.paused = not self.paused

    def move_mouse(self, x):
        if not self.paused and not self.won and not self.lost:
            self.paddle.centerx = clamp(
                x,
                self.paddle.width // 2,
                WIDTH - self.paddle.width // 2
            )

    def update(self, dt, keys):
        if self.paused or self.won or self.lost:
            return

        move = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            move -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            move += 1

        self.paddle.x += int(move * PADDLE_SPEED * dt)
        self.paddle.x = clamp(self.paddle.x, 0, WIDTH - self.paddle.width)

        if not self.running:
            self.ball.midbottom = (self.paddle.centerx, self.paddle.top - 8)
            return

        old = self.ball.copy()

        self.ball.x += int(self.vx * dt)
        self.ball.y += int(self.vy * dt)

        if self.ball.left <= 0:
            self.ball.left = 0
            self.vx = abs(self.vx)
        elif self.ball.right >= WIDTH:
            self.ball.right = WIDTH
            self.vx = -abs(self.vx)

        if self.ball.top <= 72:
            self.ball.top = 72
            self.vy = abs(self.vy)

        if self.ball.colliderect(self.paddle) and self.vy > 0:
            self.ball.bottom = self.paddle.top - 1
            self._bounce_from_paddle()

        rects = [b["rect"] for b in self.bricks]
        hit = self.ball.collidelist(rects)

        if hit >= 0:
            brick = self.bricks.pop(hit)
            self.score += brick["points"]

            if old.bottom <= brick["rect"].top or old.top >= brick["rect"].bottom:
                self.vy *= -1
            else:
                self.vx *= -1

            current = max(math.hypot(self.vx, self.vy), 1)
            new_speed = min(current + self.cfg["speed_gain"], self.cfg["max_speed"])
            self.vx = self.vx / current * new_speed
            self.vy = self.vy / current * new_speed

            if not self.bricks:
                self.won = True
                # ==================================================================
                # edited by parker
                # changing to update the leaderboard
                # ==================================================================
                report_result(f"breakout-{self.difficulty.lower()}-{self.selected_lives}", self.score)
                self.running = False

        if self.ball.top > HEIGHT:
            self.lives -= 1
            if self.lives <= 0:
                self.lost = True
                # ==================================================================
                # edited by parker
                # changing to update the leaderboard
                # ==================================================================
                report_result(f"breakout-{self.difficulty.lower()}-{self.selected_lives}", self.score)
                self.running = False
            else:
                self.running = False
                self.ball, self.vx, self.vy = self._reset_ball()

    def draw(self, screen):
        screen.fill(BG)
        pygame.draw.rect(screen, PANEL, (0, 0, WIDTH, 72))

        ui.draw_text(screen, f"Score: {self.score}", ui.font_medium, TEXT, (24, 21))
        ui.draw_text(screen, self.difficulty, ui.font_small, ACCENT, (WIDTH//2, 21), center=True)

        heart_x = WIDTH - 42
        for i in range(self.selected_lives):
            ui.draw_heart(screen, (heart_x - i*38, 34), 24, i < self.lives)

        for brick in self.bricks:
            pygame.draw.rect(screen, brick["color"], brick["rect"], border_radius=5)

        pygame.draw.rect(screen, ACCENT, self.paddle, border_radius=9)
        pygame.draw.ellipse(screen, BALL_COLOR, self.ball)

        if self.paused:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0,0,0,155))
            screen.blit(overlay, (0,0))
            ui.draw_text(screen, "PAUSED", ui.font_large, TEXT, (WIDTH//2, HEIGHT//2 - 15), center=True)
            ui.draw_text(screen, "Press P to resume", ui.font_medium, MUTED, (WIDTH//2, HEIGHT//2 + 45), center=True)
        elif self.won:
            ui.draw_overlay(screen, "YOU WIN!", ACCENT, self.score, "SPACE = play again | M = menu")
        elif self.lost:
            ui.draw_overlay(screen, "GAME OVER", (255,92,120), self.score, "SPACE = try again | M = menu")
        elif not self.running:
            ui.draw_text(
                screen,
                "SPACE/click launch | A/D or arrows move | P pause | R restart | M menu",
                ui.font_small,
                MUTED,
                (WIDTH//2, HEIGHT - 20),
                center=True
            )
