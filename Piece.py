class Piece(object):

    def __init__(self, tile, id, color="white"):
        self._color = color
        self._king = False
        self._tile = tile
        self._id = id

    @property
    def id(self):
        return self._id

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value

    @property
    def type(self):
        return self._type

    @type.setter
    def type(self, value):
        self._type = value

    @property
    def tile(self):
        return self._tile

    @tile.setter
    def tile(self, tile):
        self._tile = tile

    def update_tile(self, new_tile):
        self._tile.figure = None  # macinje sa stare pozicije isto!
        self._tile = new_tile
        new_tile.figure = self

    def delete(self):
        self._tile.figure = None  # macinje sa stare pozicije isto!
        self._tile = None

    @property
    def king(self):
        return self._king

    @king.setter
    def king(self, value):
        self._king = value
