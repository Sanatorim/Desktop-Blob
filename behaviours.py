from turtle import position

import pygame
import random as rand
import numpy as np

import player as b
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
        
global_blob: b.Blob
global_sprites = 0
global_tickspeed = 60
TICK = 1/global_tickspeed
cache = []
stats = {
    "hunger": Stat("hunger", "food", 0.5, ((TICK/60)/20), 0.5)
}

def distance_to(target: str = None, closest = False): #returns a list of sprites matching target and their rect distance
    global global_sprites, global_blob, cache
    sprites = global_sprites
    blob = global_blob
    result = {}
    for sprite in sprites:
        if sprite is blob:
            continue
        if target is not None and sprite.name == target:
            dx = sprite.rect.centerx - blob.rect.centerx
            result[sprite] = (dx)
    if closest:
        return min(result)
    else:
        return result
    
#returns a dict of incentives correlating to each object. each incentive is a value of a stats target objects distance times its value times its weight
def incentives() -> dict:
    global stats, global_blob, global_sprites
    incentives_dict = {}
    for stat in stats.values():
        distances = distance_to(stat.obj_name)
        for key, value in distances.items():
            if stat.value != 0:
                urgency = 1/(stat.value)*0.1
                weight = stat.weight
                incentives_dict[key] = (round(abs(value*urgency*weight), 3))
            else:
                incentives_dict[key] = 0
    return incentives_dict
                

def happiness() -> float:
    total_weight = sum(s.weight for s in stats.values())
    if total_weight == 0:
        return 0.0
    total = sum(s.value * s.weight for s in stats.values())
    return np.clip(total / total_weight, 0.0, 1.0)

def move_chance():
    if incentives() is not None:
        values = incentives().values()
    if len(values) == 0:
        return 0.0
    return happiness() * max(values)

cached_rect = None #cache the rect so it doesnt change every gametick and the blob knows where to go before it changes

def main(blob: b.Blob, sprites, tickspeed):
    global global_blob, global_sprites, cached_rect, global_tickspeed
    global_blob = blob
    global_sprites = sprites
    global_tickspeed = tickspeed
    global_blob.animation_speed = np.clip((happiness()**(1-happiness()))/50, 0.001, 0.1)
    global_blob.move_speed = np.clip((happiness()*stats.get("hunger").value), 0.1, 1)
    new_sprites = global_sprites
    
    for stat in stats.values(): #tick up all the stats each gametick
        stat.tick()
    
    if global_blob.state == b.IDLE:
        available_incentives = incentives()
        if available_incentives and rand.random() <= move_chance():
            target = max(available_incentives, key=available_incentives.get)
            cached_rect = target.rect.centerx
            if cached_rect is not None:
                global_blob.move(cached_rect)
    elif global_blob.state == b.MOVING:
        if cached_rect is not None:
            global_blob.move(cached_rect)