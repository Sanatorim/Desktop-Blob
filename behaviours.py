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
        
    def tick(self):
        global global_blob, global_sprites
        blob = global_blob
        sprites = global_sprites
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
global_blob: b.Blob
global_sprites = 0
stats = {
    "hunger": Stat("hunger", "food", 0.5, ((TICK/60)/20), 0.5)
}

def distance_to(sprites, blob, target=None): #not working cuz itll only return for name not instance of object
    closest = None
    if target is None:
        return None
    for sprite in sprites:
        if sprite == blob:
            continue
        if sprite.name == target:
            dx = sprite.rect.centerx - blob.rect.centerx
            dy = sprite.rect.centery - blob.rect.centery
            dist = (dx * dx + dy * dy) ** 0.5
            if closest is None or dist < closest:
                closest = dist
    return closest

def incentives() -> list: #returns an ordered list of incentives. each incentive is a value of a stats target objects distance times its value times its weight
    global stats, global_blob, global_sprites
    incentives_list = []
    for stat in stats:
        for sprite in global_sprites:
            if sprite == global_blob:
                continue
            if sprite.name == stats[stat].obj_name:
                incentives_list.append(distance_to(global_sprites, global_blob, stats[stat].obj_name)*(1/(stats[stat].value)*0.1)*stats[stat].weight)
    return incentives_list
                

def happiness() -> float:
    total_weight = sum(s.weight for s in stats.values())
    if total_weight == 0:
        return 0.0
    total = sum(s.value * s.weight for s in stats.values())
    return np.clip(total / total_weight, 0.0, 1.0)

def move_chance() -> float:
    #return happiness()
    return 0.0



def main(blob: b.Blob, sprites):
    global global_blob, global_sprites
    global_blob = blob
    global_sprites = sprites
    global_blob.animation_speed = np.clip((happiness()**(1-happiness()))/50, 0.001, 0.1)
    print(incentives()) 
    new_sprites = global_sprites
    for stat in stats:
        stats[stat].tick()
    if rand.random() <= move_chance() and blob.state == b.IDLE:
        blob.state = b.MOVING
        
        