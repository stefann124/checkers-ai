import Tile
import Piece


class Board(object):
    def __init__(self):
        self._board_table = []
        self.initialize_board()
        self.initialize_color_pieces_2()
        self._moveset = None
        self._extra_moveset = []
        self._is_black = False

        # dodato zarad efikasnosti AI-ja

    @property
    def is_black(self):
        return self._is_black

    @is_black.setter
    def is_black(self, value):
        self._is_black = value
    @property
    def moveset(self):
        return self._moveset

    @moveset.setter
    def moveset(self, value):
        self._moveset = value

    @property
    def extra_moveset(self):
        return self._extra_moveset

    @extra_moveset.setter
    def extra_moveset(self, value):
        self._extra_moveset = value

    @property
    def board_table(self):
        return self._board_table

    @board_table.setter
    def board_table(self, value):
        self._board_table = value

    def initialize_board(self):
        x = 0
        while x < 8:
            one_row = []
            y = 0
            while y < 8:
                one_row.append(Tile.Tile(x, y))
                y = y + 1

            self._board_table.append(one_row)

            x = x + 1

    def initialize_color_pieces(self):
        kolona = 0
        while kolona < 8:
            if kolona % 2 == 0:
                red = 0
                while red < 8:

                    self._board_table[kolona][red].color = "yellow"
                    self._board_table[kolona][red+1].color = "orange"

                    red = red + 2

            else:
                red = 0
                while red < 8:

                    self._board_table[kolona][red].color = "orange"
                    self._board_table[kolona][red+1].color = "yellow"

                    red = red + 2

            kolona = kolona + 1

    def initialize_color_pieces_2(self):
        bijeli_id = 12
        crni_id = 0
        for row in self._board_table:

            for tile in row:
                row, column = tile.return_position()

                if (row + column) % 2 == 0:
                    tile.color = "orange"
                    if row < 3:
                        new_piece = Piece.Piece(tile, bijeli_id)
                        bijeli_id = bijeli_id + 1
                        tile.set_figure(new_piece)
                    elif row > 4:
                        new_piece = Piece.Piece(tile, crni_id)
                        crni_id = crni_id + 1
                        new_piece.color = "black"
                        tile.set_figure(new_piece)
                else:
                    tile.color = "yellow"
