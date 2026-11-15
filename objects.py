import pygame
import animations
class Obj(pygame.sprite.Sprite):
    def __init__(self, name, obj_image):
        super().__init__()
        self.name = name
        self.image = pygame.image.load(obj_image).convert_alpha()
        self.rect = self.image.get_rect()
    def spawn(self, x, y):
        self.rect.x = x
        self.rect.y = y
        
def create_food(x, y):
    obj = Obj("food", "Sprites/food.png")
    obj.spawn(x, y)
    return obj
