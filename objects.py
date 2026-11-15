import pygame
import animations
class Obj(pygame.sprite.Sprite):
    def __init__(self, name, obj_image, x, y):
        super().__init__()
        self.name = name
        self.image = pygame.image.load(obj_image).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
def create_food(x, y):
    return Obj("food", "Sprites/food.png", x, y)

#refactor to have Obj not include rect x,y but instead just have x,y spawning done in another function inside class 