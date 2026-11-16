import pygame
import random as rand

import blob_obj as b
import animations
import objects

class Stat: #each stat should be a class of its name, what affects it, and its weight
    def __init__(self, name: str, obj: objects.Obj, up: float, down: float):
        self.name = name.lower() #may remove later bc if using dictionary this is just duplicate of dict key
        self.value = 1.0
        self.obj = obj
        self.tick_up = abs(up) #these values should only ever be positive. we change sign in tick()
        self.tick_down = abs(down) #these values should only ever be positive. we change sign in tick()
        
    def tick(self, blob):
        if blob.rect.colliderect(self.obj) and self.value <= 1.0-self.tick_up:
            self.value += self.tick_up
        else:
            self.value -= self.tick_down
            
      
HAPPINESS: float #happiness should be every individual stat times a weightz 

def main(blob: b.Blob):
  
    stats = {
        "hunger": Stat("hunger", objects.Food(), 0.5, 0.1)
    }
    for stat in stats:
        stats[stat].tick(blob)
        print(stats[stat].value)  
    move_chance = 0
    if rand.random() <= move_chance and blob.state == b.IDLE:
        blob.state = b.MOVING
        
        