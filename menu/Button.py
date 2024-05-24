
class Button(object):
    def __init__(self, x, y, image, WIN):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.WIN = WIN

    def draw(self):
        self.WIN.blit(self.image, (self.rect.x, self.rect.y))
