import pygame
import random as rand
import numpy as np

import blob_obj as b
import animations
import objects

class Stat: #each stat should be a class of its name, what affects it, and its weight
    def __init__(self, name: str, obj_name: str, up: float, down: float, weight:float, value = 1.0):
        self.name = name.lower() #may remove later bc if using dictionary this is just duplicate of dict key
        self.value = value
        self.weight = weight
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
    "hunger": Stat("hunger", "food", 0.5, ((TICK/60)/20), 0.5)
}
    
def happiness() -> float:
    total_weight = sum(s.weight for s in stats.values())
    if total_weight == 0:
        return 0.0
    total = sum(s.value * s.weight for s in stats.values())
    return np.clip(total / total_weight, 0.0, 1.0)

def main(blob: b.Blob, sprites: pygame.sprite.Group()):
    blob.animation_speed = np.clip((happiness()**(1-happiness()))/50, 0.001, 0.1)
    print(blob.animation_speed) 
    new_sprites = sprites #copy as to not mess up original
    for stat in stats:
        if sprites.has(blob):
            stats[stat].tick(blob, new_sprites)
    move_chance = 0
    if rand.random() <= move_chance and blob.state == b.IDLE:
        blob.state = b.MOVING
        
        