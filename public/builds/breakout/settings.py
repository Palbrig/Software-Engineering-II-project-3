WIDTH = 960
HEIGHT = 600
FPS = 60

BG = (17, 20, 29)
PANEL = (27, 32, 48)
TEXT = (244, 244, 255)
MUTED = (185, 193, 215)
ACCENT = (198, 247, 107)
BALL_COLOR = (255, 255, 255)
HEART_COLOR = (255, 92, 120)
HEART_EMPTY = (80, 86, 105)
BUTTON = (41, 47, 64)
BUTTON_ACTIVE = (70, 86, 52)

BRICK_COLORS = [
    (255, 110, 110),
    (255, 160, 90),
    (255, 215, 100),
    (110, 210, 255),
    (155, 135, 255),
    (235, 115, 220),
    (100, 235, 180),
]

DIFFICULTIES = {
    "Easy": {
        "ball_speed": 320,
        "paddle_width": 175,
        "rows": 5,
        "speed_gain": 2,
        "max_speed": 500,
    },
    "Medium": {
        "ball_speed": 390,
        "paddle_width": 140,
        "rows": 6,
        "speed_gain": 4,
        "max_speed": 600,
    },
    "Hard": {
        "ball_speed": 470,
        "paddle_width": 105,
        "rows": 7,
        "speed_gain": 7,
        "max_speed": 700,
    },
}

PADDLE_H = 18
PADDLE_Y = HEIGHT - 58
PADDLE_SPEED = 650

BALL_SIZE = 16

COLS = 10
BRICK_GAP = 8
BRICK_H = 26
BRICK_TOP = 102
BRICK_SIDE = 42
BRICK_W = (WIDTH - BRICK_SIDE * 2 - BRICK_GAP * (COLS - 1)) // COLS
