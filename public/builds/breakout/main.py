import asyncio
import pygame

from settings import WIDTH, HEIGHT, FPS
import ui
from menu import StartMenu
from game import BreakoutGame

pygame.init()
pygame.font.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Breakout")
clock = pygame.time.Clock()

ui.init_fonts()

async def main():
    menu = StartMenu()
    game = None
    mode = "menu"

    while True:
        dt = min(clock.tick(FPS) / 1000.0, 0.033)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return

                if mode == "menu":
                    if menu.handle_key(event.key):
                        game = BreakoutGame(menu.difficulty, menu.lives)
                        mode = "game"
                else:
                    if event.key == pygame.K_m:
                        mode = "menu"
                    elif event.key == pygame.K_p:
                        game.toggle_pause()
                    elif event.key == pygame.K_r:
                        game = BreakoutGame(game.difficulty, game.selected_lives)
                    elif event.key == pygame.K_SPACE:
                        if game.won or game.lost:
                            game = BreakoutGame(game.difficulty, game.selected_lives)
                        else:
                            game.launch()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if mode == "menu":
                    if menu.handle_click(event.pos):
                        game = BreakoutGame(menu.difficulty, menu.lives)
                        mode = "game"
                else:
                    if game.won or game.lost:
                        game = BreakoutGame(game.difficulty, game.selected_lives)
                    else:
                        game.launch()

            if event.type == pygame.MOUSEMOTION and mode == "game":
                game.move_mouse(event.pos[0])

        if mode == "game":
            game.update(dt, pygame.key.get_pressed())

        if mode == "menu":
            menu.draw(screen)
        else:
            game.draw(screen)

        pygame.display.flip()
        await asyncio.sleep(0)

asyncio.run(main())
