import pygame
import animations
IDLE = 0
MOVING = 1
class Blob(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.state = IDLE
        self.facing_right = True
        # Animation
        self.animations = {}
        self.current_frame = 0
        self.animation_speed = 0.01
        self.move_timer = 0
        self.move_speed = 1
        #spritesheets
        animations.load_animations(self)
        #images
        self.image = self.animations[self.state][0]
        self.rect = self.image.get_rect()
        #position
        self.rect.x = x
        self.rect.y = y
        self.pos_x = float(x)
        
    def update(self):
        animations.update(self)

    def idle(self):
        self.state = IDLE

    def move(self, target_x, TOLERANCE = 10):
        self.state = MOVING
        if self.rect.centerx < target_x - TOLERANCE:
            self.pos_x += self.move_speed
            self.facing_right = True
        elif self.rect.centerx > target_x + TOLERANCE:
            self.pos_x -= self.move_speed
            self.facing_right = False
        else:
            self.idle()
        self.rect.x = round(self.pos_x)