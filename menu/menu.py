import pygame


class Button(object):

    def __init__(self, x, y, image, WIN):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.WIN = WIN
        self.clicked = False

    def draw(self):
        pos = pygame.mouse.get_pos()
        action = False

        if self.rect.collidepoint(pos):

            if pygame.mouse.get_pressed()[0] == 1 and (not self.clicked):
                print("clicked")
                self.clicked = True
                action = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        self.WIN.blit(self.image, (self.rect.x, self.rect.y))
        return action


class Menu(object):
    def __init__(self, WIN):
        self.WIN = WIN
        self.return_value = False
        self.normal = Button(175, 375, self.normal_image(), WIN)
        self.forced = Button(425, 375, self.forced_image(), WIN)
        self.play = Button(300, 475, self.play_image(), WIN)
        self.quit = False

    def normal_image(self):
        normal_image = pygame.image.load("menu/Normal.png").convert_alpha()
        return normal_image

    def forced_image(self):
        normal_image = pygame.image.load("menu/Image.png").convert_alpha()
        return normal_image

    def play_image(self):
        normal_image = pygame.image.load("menu/Play.png").convert_alpha()
        return normal_image

    def draw_buttons(self):
        if self.normal.draw():
            self.return_value = False

        if self.play.draw():
            self.quit = True
        if self.forced.draw():
            self.return_value = True

    def menu_launch(self):
        run = True
        FPS = 60
        clock = pygame.time.Clock()
        self.WIN.fill((255, 165, 0))

        while run:
            clock.tick(FPS)
            self.WIN.fill((255, 165, 0))
            self.draw_buttons()

            for event in pygame.event.get():
                if event.type == pygame.QUIT or self.quit:
                    run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pass
            pass
            pygame.display.update()

        return self.return_value
