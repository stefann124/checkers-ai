import copy
import time


class ObjectTree(object):
    def __init__(self, game):
        self._game = game
        self._first_board = game.board
        self._possibilities_list = []
        self.supplemented_init()
        self._time = 3
        self._board_to_be_played = None
        self._choosable_moves = {}

    @property
    def game(self):
        return self._game

    @game.setter
    def game(self, value):
        self._game = value

    @property
    def possibilities_list(self):
        return self._possibilities_list

    @possibilities_list.setter
    def possibilities_list(self, value):
        self._possibilities_list = value

    def supplemented_init(self):
        new_single = single_state(self._first_board)
        self._possibilities_list.append([new_single])

    def point_calculator(self, single_state):
        points = 0
        board_table = single_state.board.board_table

        for row in board_table:
            for tile in row:
                points += self.tile_points(tile)

        if single_state.board.extra_moveset:
            if single_state.board.is_black:
                points += 1
            else:
                points -= 1
               
        single_state._points = points
        return points

    def tile_points(self, tile):

        points = 0
        if tile.figure is None:
            return points
        else:
            piece = tile.figure
            points = 1
            if piece.king:
                points += 0.5
            if tile.row == 0 or tile.row == 7:
                points += 0.10
            if tile.column == 0 or tile.column == 7:
                points += 0.15

        if piece.color == "white":
            points = -points

        return points

    def create_proper_game(self):
        proper_game_copy = copy.deepcopy(self._game)
        return proper_game_copy

    def upper_boards_creator(self):
        n = 0
        beginning_time = time.time()  # trenutno vrijeme
        game = self.create_proper_game()
        current_time = time.time()
        CURRENT_BOARD = copy.deepcopy(self._game.board)
        game.board = CURRENT_BOARD
        game.svoj_na_svome()

        self.boards_creator(beginning_time, game)

        id = 0
        for possibility in self._possibilities_list[1]:
            self._choosable_moves[id] = possibility
            id = id + 1

        while current_time - beginning_time < self._time and n < 50:
            n = n+1
            self.boards_creator(beginning_time, game)
            current_time = time.time()
        print(beginning_time - current_time)
        print(len(self._possibilities_list))

    def boards_creator(self, beginning_time, game):  # stvara citav sledeci nivo
        new_depth = []
        last_level = len(self._possibilities_list) - 1
        is_black = False
        if last_level % 2 == 0:
            is_black = True

        for single_state_upper in self._possibilities_list[last_level]:   # stvara sve potomke jednog

            current_time = time.time()
            if current_time - beginning_time > self._time:
                print("***********************************************************************************************")
                return

            game.board = single_state_upper.board
            game._black_turn = is_black
            game.initialize_piece_lists()
            game.svoj_na_svome()

            movesets_list = self.list_of_moves(game)
            list_of_children = self.movesets_player(game, movesets_list)

            for child in list_of_children:  # ovo su boardovoi
                single_state_lower = single_state(child)
                new_depth.append(single_state_lower)
                single_state_upper.add_children(single_state_lower)

        self._possibilities_list.append(new_depth)

    def list_of_moves(self, game):
        game.svoj_na_svome()  # DODATO KAO ZADNJI KOUNTERMEZER AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
        movesets = []
        current_pieces = game.white_pieces
        if game.black_turn:
            current_pieces = game.black_pieces

        for piece in current_pieces:
            current_tile = piece.tile
            possible_tiles = game.upper_choice_checker(current_tile)
            if not possible_tiles:
                continue
            else:
                for possible_tile in possible_tiles:
                    moveset = (current_tile, possible_tile)
                    movesets.append(moveset)

        return movesets

    def movesets_player(self, game, movesets):  # ovo se poziva da se nadju sva sledeca stanja JEDNOG STANJA
        given_board = game.board
        list_of_boards = []
        real_current_turn = game.black_turn

        for moveset in movesets:

            current_tile, moving_tile = moveset
            fresh_copy_board = copy.deepcopy(given_board)
            game.black_turn = real_current_turn

            game.board = fresh_copy_board
            current_turn = game.black_turn
            game.svoj_na_svome()

            game.move_piece(current_tile, moving_tile)
            if current_turn == game.black_turn:

                game.board._moveset = moveset
                game.board._is_black = current_turn
                game.board.extra_moveset = moveset  # koristim kao naznaku da ima ekstra
                list_of_boards.append(game.board)

            else:
                game.board._moveset = moveset
                list_of_boards.append(game.board)

            game.black_turn = real_current_turn  # moras da resetujes ciji je potez

        game.board = given_board
        game.svoj_na_svome()
        return list_of_boards

    # ladno ce morati da bude rekurzivna, tjst jedan njen dio
    def moveset_fixer(self, game, moving_tile):
        current_turn = game.black_turn
        current_board = game.board
        list_of_boards = []
        self.moveset_fixer_lower(game, moving_tile, list_of_boards)

        game.board = current_board
        game.black_turn = current_turn
        game.svoj_na_svome()

        return list_of_boards

    def moveset_fixer_lower(self, game, moving_tile, list_of_all):
        available_moves = game.upper_choice_checker(moving_tile)
        current_turn = game.black_turn
        given_game_board = game.board

        for available_move in available_moves:

            game.black_turn = current_turn
            copy_board = copy.deepcopy(given_game_board)
            game.board = copy_board
            game.svoj_na_svome()

            game.move_piece(moving_tile, available_move)
            if current_turn == game.black_turn:
                self.moveset_fixer_lower(game, available_move, list_of_all)
            else:
                list_of_all.append(game.board)

        return game.board

    def minmaxer(self, og_state, t):

        if not og_state.children:
            og_state.points = self.point_calculator(og_state)
            return og_state.points

        points = self.minmaxer(og_state.children[0], -t)

        if t == 1:
            for child in og_state.children:  # slucaj maximizer
                child_point = self.minmaxer(child, -t)
                if points < child_point:
                    points = child_point

        elif t == -1:  # slucaj minimizer
            for child in og_state.children:
                child_point = self.minmaxer(child, -t)
                if points > child_point:
                    points = child_point

        og_state.points = points
        return points

    def minmaxer2(self, og_state, t, alfa=-99, beta=99):

        if not og_state.children:
            og_state.points = self.point_calculator(og_state)
            return og_state.points

        if t == 1:
            for child in og_state.children:  # slucaj maximizer
                child_point = self.minmaxer2(child, -t, alfa, 99)  # maximizer koristi alfu, i to salje kao zahtjev
                if alfa < child_point:
                    alfa = child_point
                    if alfa > beta:
                        og_state.points = alfa
                        return alfa
            og_state.points = alfa
            return alfa

        elif t == -1:  # slucaj minimizer
            for child in og_state.children:
                child_point = self.minmaxer2(child, -t, -99, beta)           # minmajzr za mjesto zahtjeva koristi betu
                if beta > child_point:
                    beta = child_point
                    if beta < alfa:  # gori od najgoreg svog oca, otac je maximizer dakle beskoristan je
                        og_state.points = beta
                        return beta

            og_state.points = beta
            return beta

    def evaluator_starter(self):
        #  uvijek pocinje sa bijem na potezu, tjst t = 1:
        t = 1
        self.minmaxer2(self._possibilities_list[0][0], t)
        points = -99
        winning_board = None

        for state_key in self._choosable_moves:
            # print("PROSO JE JEDAN STATE")
            state = self._choosable_moves[state_key]
            if points < state.points:
                # print("winning board je dobio nesto")
                winning_board = state.board
                points = state.points

        self._board_to_be_played = winning_board
        # print(winning_board)

    def play_turn(self):
        self.evaluator_starter()
        current_tile, moving_tile = self._board_to_be_played.moveset

        self._game.move_piece(current_tile, moving_tile)
        if not self._board_to_be_played.extra_moveset:
            self._game.black_turn = False
        return moving_tile, current_tile

    def childless(self):
        len1 = len(self._possibilities_list) - 3  # jedan uvijek za najnici nivo, 1 za sledeci, i jos jedan do fula

        while len1 > 0:
            for state in self._possibilities_list[len1]:
                if not state.children:
                    print("NEMA DJECU A MORA IMATI BRT")

            len1 = len1 - 1


class single_state(object):
    def __init__(self, board, is_black=False):
        self._board = board
        self._points = 0
        self._parent = None
        self._children = []
        self._is_black = is_black
        self._moveset = None
        self._moveset_extra = None

    @property
    def points(self):
        return self._points

    @points.setter
    def points(self, value):
        self._points = value

    @property
    def parent(self):
        return self._parent

    @parent.setter
    def parent(self, value):
        self._parent = value

    @property
    def children(self):
        return self._children

    @children.setter
    def children(self, child):
        self._children.append(child)

    def add_children(self, child):
        self._children.append(child)
        child.parent = self

    @property
    def board(self):
        return self._board

    @board.setter
    def board(self, value):
        self._board = value

    @property
    def is_black(self):
        return self._is_black

    @is_black.setter
    def is_black(self, value):
        self._is_black = value
