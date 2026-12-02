import pygame
import ui
from settings import WIDTH, BG, MUTED, ACCENT, BUTTON, BUTTON_ACTIVE, DIFFICULTIES

DIFFICULTY_BUTTONS = {
    "Easy": pygame.Rect(205, 235, 170, 58),
    "Medium": pygame.Rect(395, 235, 170, 58),
    "Hard": pygame.Rect(585, 235, 170, 58),
}
LIFE_BUTTONS = {
    1: pygame.Rect(295, 350, 95, 64),
    2: pygame.Rect(432, 350, 95, 64),
    3: pygame.Rect(569, 350, 95, 64),
}
START_BUTTON = pygame.Rect(355, 470, 250, 64)

class StartMenu:
    def __init__(self):
        self.difficulty = "Medium"
        self.lives = 3

    def handle_key(self, key):
        if key == pygame.K_e:
            self.difficulty = "Easy"
        elif key == pygame.K_m:
            self.difficulty = "Medium"
        elif key == pygame.K_h:
            self.difficulty = "Hard"
        elif key == pygame.K_1:
            self.lives = 1
        elif key == pygame.K_2:
            self.lives = 2
        elif key == pygame.K_3:
            self.lives = 3
        elif key in (pygame.K_RETURN, pygame.K_SPACE):
            return True
        return False

    def handle_click(self, pos):
        for name, rect in DIFFICULTY_BUTTONS.items():
            if rect.collidepoint(pos):
                self.difficulty = name
        for count, rect in LIFE_BUTTONS.items():
            if rect.collidepoint(pos):
                self.lives = count
        return START_BUTTON.collidepoint(pos)

    def draw(self, screen):
        screen.fill(BG)
        ui.draw_text(screen, "BREAKOUT", ui.font_title, ACCENT, (WIDTH//2, 90), center=True)
        ui.draw_text(
            screen,
            "Choose difficulty and starting lives",
            ui.font_medium,
            MUTED,
            (WIDTH//2, 152),
            center=True
        )

        ui.draw_text(screen, "DIFFICULTY", ui.font_small, MUTED, (WIDTH//2, 205), center=True)
        for name, rect in DIFFICULTY_BUTTONS.items():
            ui.draw_button(screen, rect, name, self.difficulty == name)

        ui.draw_text(screen, "STARTING LIVES", ui.font_small, MUTED, (WIDTH//2, 325), center=True)

        for count, rect in LIFE_BUTTONS.items():
            active = self.lives == count
            pygame.draw.rect(screen, BUTTON_ACTIVE if active else BUTTON, rect, border_radius=10)
            pygame.draw.rect(screen, ACCENT if active else (82,89,112), rect, 2, border_radius=10)

            start_x = rect.centerx - ((count - 1) * 18)
            for i in range(count):
                ui.draw_heart(screen, (start_x + i*36, rect.centery), 24, True)

        cfg = DIFFICULTIES[self.difficulty]
        ui.draw_text(
            screen,
            f"{self.difficulty}: ball {cfg['ball_speed']} | paddle {cfg['paddle_width']} | {cfg['rows']} brick rows",
            ui.font_small,
            MUTED,
            (WIDTH//2, 445),
            center=True
        )

        ui.draw_button(screen, START_BUTTON, "START GAME", True)

        ui.draw_text(
            screen,
            "1/2/3 lives | E/M/H difficulty | Enter start",
            ui.font_small,
            MUTED,
            (WIDTH//2, 558),
            center=True
        )
