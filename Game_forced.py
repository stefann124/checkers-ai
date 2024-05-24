import Game


class GameForced(Game.Game):

    def __init__(self):
        super().__init__()
        self._can_jump = []
        self._last_jumped = None
        self_is_forced = True
        self._last_played = None

    def jumpers_finder(self):
        pieces_for_finding = self.jf_turn()
        can_jump = []

        for piece in pieces_for_finding:
            jumpable_tiles = self.jumpable_tiles(piece)

            if jumpable_tiles:
                can_jump.append(piece)

        self._can_jump = can_jump

    def jf_turn(self):
        if self._black_turn:
            return self._black_pieces
        else:
            return self._white_pieces

    def jumpable_tiles(self, piece):
        tile = piece.tile
        movable_tiles = self.move_finder_unforced(tile)
        jumpable_tiles = []
        for movable_tile in movable_tiles:
            if abs(movable_tile.row - tile.row) > 1:
                jumpable_tiles.append(movable_tile)

        return jumpable_tiles

    def upper_choice_checker(self, old_tile):

        # dodato zbog AI
        old_tile = self._board.board_table[old_tile.row][old_tile.column]
        # dodato zvbog AI

        if not self.choice_validator(old_tile):
            return []

        if not self._can_jump:
            available_tiles = self.move_finder_unforced(old_tile)
            return available_tiles

        else:
            piece = old_tile.figure
            if self.is_jumper(piece):
                avaiable_tiles = self.jumpable_tiles(piece)
                return avaiable_tiles
            else:
                return []
            pass

    def is_jumper(self, piece):
        it_is = False
        piece_row = piece.tile.row
        piece_column = piece.tile.column
        for piece_possible in self._can_jump:
            piece_possible_row = piece_possible.tile.row
            piece_possible_column = piece_possible.tile.column

            if piece_row == piece_possible_row and piece_column == piece_possible_column:
                it_is = True

        return it_is

    def move_piece(self, old_tile, new_tile):

        # dodato zbog AI
        old_tile = self._board.board_table[old_tile.row][old_tile.column]
        # dodato zvbog AI

        # dodato zbog AI
        new_tile = self._board.board_table[new_tile.row][new_tile.column]
        # dodato zvbog AI

        piece = old_tile.figure
        piece.update_tile(new_tile)
        #  ovdje bih provjerio za taj piece, koji je na novom tile, da li moze opet da jede

        if self.delete_checker(old_tile, new_tile) and self.jumpable_tiles(piece):
            self._last_jumped = piece
            self._can_jump = [piece]

        else:
            self._black_turn = not self._black_turn  # PROMJENA CIJI JE POTEZ
            self._last_jumped = None
            self.jumpers_finder()

        self.king_checker(new_tile)

    def svoj_na_svome(self):
        self.initialize_piece_lists()
        self.initilaize_last_jumped()
        self.initialize_jumpers_list()

    def initilaize_last_jumped(self):
        if self._last_jumped:
            row, column = self._last_jumped.tile.return_position()
            piece = self._board.board_table[row][column]
            self._last_played = piece

    def initialize_jumpers_list(self):
        can_jump = []
        for piece in self._can_jump:
            try:
                row, column = piece.tile.return_position()
                piece_real = self._board.board_table[row][column].figure
                can_jump.append(piece_real)
            except:
                pass

        self._can_jump = can_jump

    @property
    def can_jump(self):
        return self._can_jump

    @can_jump.setter
    def can_jump(self, value):
        self._can_jump = value

    @property
    def last_jumped(self):
        return self._last_jumped

    @last_jumped.setter
    def last_jumped(self, value):
        self._last_jumped = value
