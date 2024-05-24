import pygame
from GUI_constants import *
import GUI_ploca


class GUIPrelaz(object):
    def __init__(self, WIN, game):
        self._WIN = WIN
        self._game = game
        self._board_table = game.board.board_table
        self._GUI_tiles = []
        self.init_tiles()
        self.highlighted_list = []
        self._last_clicked = None
        self._last_position = None
        self._last_position_moved = None

    @property
    def last_position(self):
        return self._last_position

    @last_position.setter
    def last_position(self, value):
        self._last_position = value

    @property
    def last_position_moved(self):
        return self._last_position_moved

    @last_position_moved.setter
    def last_position_moved(self, value):
        self._last_position_moved = value

    def init_tiles(self):
        for row in self._board_table:
            row_add = []
            for tile in row:
                GUI_tile = GUI_ploca.GUIPloca(tile)
                row_add.append(GUI_tile)
            self._GUI_tiles.append(row_add)

    def GUI_updater(self, game_new):
        self._game = game_new
        board = self._game.board
        self._board_table = self._game.board.board_table

    def update_screen(self):
        for row in self._GUI_tiles:
            for tile in row:
                self.draw_tile(tile)
                self.draw_piece(tile)

    def draw_tile(self, GUI_tile):
        tile = GUI_tile.tile
        color = tile.color
        COLOR = None
        if color == "yellow":
            COLOR = YELLOW
        else:
            COLOR = ORANGE

        pygame.draw.rect(self._WIN, COLOR,
                         (tile.column * SQUARE_SIZE, tile.row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

        if GUI_tile.highlighted:
            pygame.draw.circle(self._WIN, BLUE, (tile.column * SQUARE_SIZE + 50,
                                                 tile.row * SQUARE_SIZE + 50), 15)

        if GUI_tile.tile == self._last_position:
            pygame.draw.rect(self._WIN, BLUE_LIGHT,
                             (tile.column * SQUARE_SIZE, tile.row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 4)

        if GUI_tile.tile == self._last_position_moved:
            pygame.draw.rect(self._WIN, BLUE_LIGHT,
                             (tile.column * SQUARE_SIZE, tile.row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 4)

    def draw_piece(self, GUI_tile):
        tile = GUI_tile.tile
        piece = tile.return_piece()
        if piece is None:
            return
        COLOR = None
        if piece.color == "black":
            COLOR = BLACK
        else:
            COLOR = WHITE
        pygame.draw.circle(self._WIN, COLOR, (tile.column * SQUARE_SIZE + 50, tile.row * SQUARE_SIZE + 50), 35)

        if piece.king:
            pygame.draw.circle(self._WIN, CROWN, (tile.column * SQUARE_SIZE + 50, tile.row * SQUARE_SIZE + 50), 15)

    def click_reaction(self, row, col):
        tile = self._board_table[row][col]
        tiles_list = self._game.upper_choice_checker(tile)

        GUI_tile = self.find_GUI_tile(tile)
        if GUI_tile.highlighted:
            self.highlighted_clicked(tile)
        else:

            GUI_tile_list = []
            if tiles_list:
                self.empty_highlights()
                for GUI_tile_row in self._GUI_tiles:
                    for GUI_tile in GUI_tile_row:
                        for tile_helping in tiles_list:
                            if GUI_tile.tile == tile_helping:
                                GUI_tile.highlighted = True
                                self.highlighted_list.append(GUI_tile)
                                break
            else:
                self.empty_highlights()
                print("akc")

        self.update_screen()
        pygame.display.update()
        self._last_clicked = tile

    def empty_highlights(self):
        for element in self.highlighted_list:
            element.highlighted = False
        self.highlighted_list.clear()

    def highlighted_clicked(self, new_tile):
        self._game.move_piece(self._last_clicked, new_tile)
        self._last_position = new_tile
        self._last_position_moved = self._last_clicked
        self.empty_highlights()

    def find_GUI_tile(self, tile):
        for row in self._GUI_tiles:
            for GUI_tile in row:
                if GUI_tile.tile == tile:
                    return GUI_tile

# SVAKA FUNKCIJA KOJA VRSI PROMJENE KOJE SU DJ GRAFICKE PRIRODE ODMA POZIVA FUNKCIJU ZA CRTANJE!!!!
# POTENCIJALNO I DISPLAY UPDATE!!!

    def check_victory(self):
        state = self._game.check_end()
        if state is None:
            return False
        pygame.time.wait(2000)
        self._WIN.fill(ORANGE)
        text = ""
        if state == 1:
            text = "Crni je dobio!!"
        else:
            text = "Bijeli je dobio"
        pygame.font.init()
        font = pygame.font.Font(pygame.font.get_default_font(), 32)
        text = font.render(text, True, WHITE, BLACK)
        text_rect = text.get_rect()
        text_rect.center = (400, 400)

        self._WIN.blit(text, text_rect)
        pygame.display.update()
        pygame.time.wait(10000)

        return True
