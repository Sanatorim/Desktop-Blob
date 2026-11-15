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
        # Load spritesheets
        animations.load_animations(self)
        # Starting image
        self.image = self.animations[self.state][0]
        self.rect = self.image.get_rect()
        # Position
        self.rect.x = x
        self.rect.y = y
        
    def update(self):
        animations.update(self)

    