import pygame
import animations
class Obj(pygame.sprite.Sprite):
    def __init__(self, name, obj_image):
        super().__init__()
        self.name = name.lower() #for the sake of consistency 
        self.image = pygame.image.load(obj_image).convert_alpha()
        self.dokill = False
        self.rect = self.image.get_rect()
    def spawn(self, x, y):
        self.rect.x = x
        self.rect.y = y
        
class Food(Obj):
    def __init__(self):
        super().__init__("food", "Sprites/food.png")
        self.dokill = True

def create_food(x, y):
    obj = Food()
    obj.spawn(x, y)
    return obj

