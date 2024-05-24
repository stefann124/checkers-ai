
import Game
import pygame
from GUI_constants import *
from GUI_prelaz import GUIPrelaz
from menu import menu
import Game_forced
import AI

FPS = 60

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Checkers")


def row_col_mouse(pos):
    x, y = pos
    row = y//SQUARE_SIZE
    col = x//SQUARE_SIZE

    return row, col


def main():

    run = True
    clock = pygame.time.Clock()
    game = Game.Game()
    menu_window = menu.Menu(WIN)

    is_forced = menu_window.menu_launch()
    print(is_forced)
    if is_forced:
        game = Game_forced.GameForced()
    GUI = GUIPrelaz(WIN, game)

    while run:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                position = pygame.mouse.get_pos()
                row, col = row_col_mouse(position)
                print(row, col)
                GUI.click_reaction(row, col)
                pass
        pass
        GUI.update_screen()
        pygame.display.update()

        if game.black_turn:

            game_engine = AI.ObjectTree(game)
            game_engine.upper_boards_creator()
            print("NAJVECA DUBINA JE:", len(game_engine.possibilities_list))
            last_tile, last_tile_moved = game_engine.play_turn()
            GUI.last_position = last_tile
            GUI.last_position_moved = last_tile_moved
            GUI.GUI_updater(game)

        GUI.update_screen()
        pygame.display.update()

        if GUI.check_victory():

            run = False

    pygame.quit()


main()
