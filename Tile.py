
class Tile(object):
    def __init__(self, row, column):
        self._color = "yellow"
        self._figure = None
        self._row = row
        self._column = column

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value

    @property
    def figure(self):
        return self._figure

    @figure.setter
    def figure(self, value):
        self._figure = value

    def set_figure(self, piece):
        piece.update_tile(self)

    @property
    def column(self):
        return self._column

    @column.setter
    def column(self, value):
        self._column = value

    @property
    def row(self):
        return self._row

    @row.setter
    def row(self, value):
        self._row = value

    def return_position(self):
        return self._row, self._column

    def return_piece(self):
        return self._figure
