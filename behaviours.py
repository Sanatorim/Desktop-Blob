import pygame
import random as rand

import blob_obj as b
import animations
import objects

class Stat: #each stat should be a class of its name, what affects it, and its weight
    def __init__(self, name: str, obj_name: str, up: float, down: float, value = 1.0):
        self.name = name.lower() #may remove later bc if using dictionary this is just duplicate of dict key
        self.value = value
        self.obj_name = obj_name
        self.tick_up = abs(up) #these values should only ever be positive. we change sign in tick()
        self.tick_down = abs(down) #these values should only ever be positive. we change sign in tick()
        
    def tick(self, blob: b.Blob, sprites: pygame.sprite.Group()):
        hits = pygame.sprite.spritecollide(blob, sprites, False)
        collided = False
        for hit in hits:
            if hit is blob:
                continue
            if hit.name == self.obj_name:
                collided = True
                if hit.dokill:
                    hit.kill()
        if collided:
            self.value = min(1.0, self.value + self.tick_up)
        else:
            self.value = max(0.0, self.value - self.tick_down)
        collided = False
        
TICK = 1/60

stats = {
    "hunger": Stat("hunger", "food", 0.5, ((TICK)/60)/20)
}
    
HAPPINESS: float #happiness should be every individual stat times a weightz 

def main(blob: b.Blob, sprites: pygame.sprite.Group()):
    #blob.animation_speed = clamp((HAPPINESS**(1-HAPPINESS))/10, 0.001, 0.1) maybe integrate later lol. leave for now
    new_sprites = sprites #copy as to not mess up original
    for stat in stats:
        if sprites.has(blob):
            stats[stat].tick(blob, new_sprites)
    move_chance = 0
    if rand.random() <= move_chance and blob.state == b.IDLE:
        blob.state = b.MOVING
        
        