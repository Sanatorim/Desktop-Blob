import pygame
import animations
EMPTY = 0
FIFTEEN = 1
THIRTY = 2
HALF = 3
SIXTY = 4
SEVENTYFIVE = 5
FULL = 6
class Bar(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.name = "bar"
        self.states = [EMPTY, FIFTEEN, THIRTY, HALF, SIXTY, SEVENTYFIVE, FULL]
        self.state = 0
        self.frames = {}
        self.current_frame = 0
        animations.load_bar_animations(self)
        self.image = self.frames[self.state]
        self.rect = self.image.get_rect()
        #position
        self.rect.x = x
        self.rect.y = y