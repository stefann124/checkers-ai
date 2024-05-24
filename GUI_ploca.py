

class GUIPloca(object):
    def __init__(self, tile):
        self._tile = tile
        self._highlighted = False

    @property
    def highlighted(self):
        return self._highlighted

    @highlighted.setter
    def highlighted(self, value):
        self._highlighted = value

    @property
    def tile(self):
        return self._tile

    @tile.setter
    def tile(self, value):
        self._tile = value
