import pygame
import behaviours
import animations
EMPTY = 0
FIFTEEN = 1
THIRTY = 2
HALF = 3
SIXTY = 4
SEVENTYFIVE = 5
FULL = 6

class Bar(pygame.sprite.Sprite):
    def __init__(self, x, y, stat: behaviours.Stat = None):
        super().__init__()
        self.name = "bar"
        self.states = [EMPTY, FIFTEEN, THIRTY, HALF, SIXTY, SEVENTYFIVE, FULL]
        self.current_state = FULL
        self.frames = {}
        self.current_frame = 0
        animations.load_bar_animations(self)
        self.image = self.frames[self.current_state]
        self.rect = self.image.get_rect()
        
        self.stat = stat
        #position
        self.rect.x = x
        self.rect.y = y

    def update(self, num=None):
        if num is None:
            if self.stat is None:
                return
            num = self.stat.value

        num = max(0.0, min(1.0, num))
        index = round(num * (len(self.states) - 1))
        self.current_state = self.states[index]
        self.image = self.frames[self.current_state]

class Text:
    def __init__(self, text, font, x=0, y=0, antialias=False, color=(255, 255, 255)):
        self.text = text
        self.x = x
        self.y = y
        self.image = font.render(text, antialias, color)

    def render_self(self, screen):
        screen.blit(self.image, (self.x, self.y))