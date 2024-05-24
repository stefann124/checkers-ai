import Board


class Game(object):
    def __init__(self):
        self._board = Board.Board()
        self._forced = False

        self._black_turn = True
        self._white_pieces = []
        self._black_pieces = []
        self.initialize_piece_lists()

    @property
    def forced(self):
        return self._forced

    @forced.setter
    def forced(self, boolean):
        self._forced = boolean

    @property
    def board(self):
        return self._board

    @property
    def black_turn(self):
        return self._black_turn

    @black_turn.setter
    def black_turn(self, value):
        self._black_turn = value

    @board.setter
    def board(self, value):
        self._board = value

    def display(self):
        for row in self._board.board_table:

            for tile in row:

                self.tile_display(tile)
            print()

    def tile_display(self, tile):
        if tile.color == "yellow":
            print("Y", end="")
        else:
            piece = tile.return_piece()
            if piece is None:
                print("O", end="")
            elif piece.color == "black":
                if piece.type == "king":
                    print("B", end="")
                else:
                    print("b", end="")
            else:
                if piece.type == "king":
                    print("W", end="")
                else:
                    print("w", end="")

    def initialize_piece_lists(self):
        self._black_pieces = []
        self._white_pieces = []
        board_table = self.board.board_table

        for row in board_table:
            for tile in row:
                if tile.figure is not None:
                    self.add_piece_to_list(tile.figure)

    def add_piece_to_list(self, piece):
        if piece.color == "white":
            self._white_pieces.append(piece)
        else:
            self._black_pieces.append(piece)

    def move_piece(self, old_tile, new_tile):
        # dodato zbog AI
        old_tile = self._board.board_table[old_tile.row][old_tile.column]
        # dodato zvbog AI

        # dodato zbog AI
        new_tile = self._board.board_table[new_tile.row][new_tile.column]
        # dodato zvbog AI

        piece = old_tile.figure
        piece.update_tile(new_tile)
        self._black_turn = not self._black_turn
        self.delete_checker(old_tile, new_tile)
        self.king_checker(new_tile)

    def delete_piece(self, tile):
        figure = tile.figure
        tile.figure.delete()
        list_of_figures = self.figure_color(figure)

        loop_len = len(list_of_figures)

        for i in range(loop_len):
            if figure == list_of_figures[i]:
                list_of_figures.pop(i)

                break

        for piece in list_of_figures:
            if figure == piece:
                list_of_figures.remove(piece)

    def figure_color(self, piece):
        color = piece.color
        if color == "black":
            return self._black_pieces
        else:
            return self._white_pieces

    def delete_checker(self, old_tile, new_tile):
        old_row, old_col = old_tile.return_position()
        new_row, new_col = new_tile.return_position()

        row_difference = abs(new_row - old_row)

        if row_difference > 1:
            middle_row = (new_row + old_row) // 2
            middle_col = (new_col + old_col) // 2

            middle_piece = self._board.board_table[middle_row][middle_col]
            self.delete_piece(middle_piece)
            return True
        return False

    def king_checker(self, new_tile):
        piece = new_tile.figure
        piece_color = piece.color
        row, col = new_tile.return_position()
        if (row == 7 and piece_color == "white") or (row == 0 and piece_color == "black"):
            piece.king = True

    def choice_validator(self, old_tile):
        acceptable = False
        piece = old_tile.figure
        if piece is None:
            return acceptable

        piece_color = piece.color

        if (piece_color == "white" and not self._black_turn) or (piece_color == "black" and self._black_turn):
            acceptable = True

        return acceptable

    def upper_choice_checker(self, old_tile):
        # dodato zbog AI
        old_tile = self._board.board_table[old_tile.row][old_tile.column]
        # dodato zvbog AI
        if not self.choice_validator(old_tile):
            return []
        available_tiles = self.move_finder_unforced(old_tile)
        return available_tiles

    def move_finder_unforced(self, tile):
        piece = tile.figure
        if piece is None:
            return []

        is_king = piece.king
        current_x, current_y = tile.return_position()

        rower = 1
        if self._black_turn:
            rower = -1

        available_tiles = self.moves_calculator(piece, current_x, current_y, rower, is_king)
        return available_tiles

    def moves_calculator(self, piece, current_row, current_col, rower, is_king):
        possible_tiles = []
        move = self.move_calculator(piece, current_row, current_col, rower, 1)
        if move is not None:
            possible_tiles.append(move)
        move = self.move_calculator(piece, current_row, current_col, rower, -1)
        if move is not None:
            possible_tiles.append(move)

        if is_king:
            rower = -rower
            move = self.move_calculator(piece, current_row, current_col, rower, 1)
            if move is not None:
                possible_tiles.append(move)
            move = self.move_calculator(piece, current_row, current_col, rower, -1)
            if move is not None:
                possible_tiles.append(move)

        return possible_tiles

    def move_calculator(self, piece, current_row, current_col, rower, columner):
        possible_tile = None
        board_table = self._board.board_table
        left_upper_row = current_row + rower
        left_upper_col = current_col + columner

        if -1 < left_upper_row < 8 and -1 < left_upper_col < 8:
            left_upper_tile = board_table[left_upper_row][left_upper_col]
            if left_upper_tile.figure is None:
                possible_tile = left_upper_tile
            else:
                if piece.color != left_upper_tile.figure.color:
                    left_upper_row = left_upper_row + rower
                    left_upper_col = left_upper_col + columner
                    if -1 < left_upper_row < 8 and -1 < left_upper_col < 8:
                        old_left_upper_tile = left_upper_tile
                        left_upper_tile = board_table[left_upper_row][left_upper_col]
                        if left_upper_tile.figure is None:
                            possible_tile = left_upper_tile

        return possible_tile

    def svoj_na_svome(self):
        pass

    def check_end(self):
        if len(self._white_pieces) == 0:
            return 1
        elif len(self._black_pieces) == 0:
            return -1

        they_exist = self.check_moves_existing(self._black_turn)

        if not they_exist:
            if self._black_turn:
                return -1
            else:
                return 1

    def check_moves_existing(self, is_black):
        pieces = self._white_pieces
        if is_black:
            pieces = self._black_pieces

        they_exist = False
        for piece in pieces:
            moves = self.move_finder_unforced(piece.tile)
            if moves:
                they_exist = True

        return they_exist

    @property
    def white_pieces(self):
        return self._white_pieces

    @white_pieces.setter
    def white_pieces(self, value):
        self._white_pieces = value

    @property
    def black_pieces(self):
        return self._black_pieces

    @black_pieces.setter
    def black_pieces(self, value):
        self._black_pieces = value
