import pygame
from settings import (
    WIDTH, HEIGHT, TEXT, MUTED, ACCENT,
    HEART_COLOR, HEART_EMPTY, BUTTON, BUTTON_ACTIVE
)

font_small = None
font_medium = None
font_large = None
font_title = None

def init_fonts():
    global font_small, font_medium, font_large, font_title
    font_small = pygame.font.Font(None, 26)
    font_medium = pygame.font.Font(None, 36)
    font_large = pygame.font.Font(None, 68)
    font_title = pygame.font.Font(None, 92)

def draw_text(screen, text, font, color, pos, center=False):
    img = font.render(text, True, color)
    rect = img.get_rect()
    if center:
        rect.center = pos
    else:
        rect.topleft = pos
    screen.blit(img, rect)

def draw_heart(screen, center, size=24, filled=True):
    color = HEART_COLOR if filled else HEART_EMPTY
    x, y = center
    r = size // 4
    pygame.draw.circle(screen, color, (x - r, y - r // 2), r)
    pygame.draw.circle(screen, color, (x + r, y - r // 2), r)
    pygame.draw.polygon(
        screen,
        color,
        [(x - 2*r, y - r//2), (x + 2*r, y - r//2), (x, y + 2*r)]
    )

def draw_button(screen, rect, label, active=False):
    fill = BUTTON_ACTIVE if active else BUTTON
    border = ACCENT if active else (82, 89, 112)
    pygame.draw.rect(screen, fill, rect, border_radius=10)
    pygame.draw.rect(screen, border, rect, 2, border_radius=10)
    draw_text(screen, label, font_medium, TEXT, rect.center, center=True)

def draw_overlay(screen, title, title_color, score, footer):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 170))
    screen.blit(overlay, (0, 0))
    draw_text(screen, title, font_large, title_color, (WIDTH//2, HEIGHT//2 - 40), center=True)
    draw_text(screen, f"Score: {score}", font_medium, TEXT, (WIDTH//2, HEIGHT//2 + 18), center=True)
    draw_text(screen, footer, font_small, MUTED, (WIDTH//2, HEIGHT//2 + 66), center=True)
