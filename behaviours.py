import pygame
import random as rand

import blob_obj as b
import animations

class Stat: #each stat should be a class of its name, what affects it, and its weight
    def __init__(self, name):
        self.name = name

HAPPINESS: float #happiness should be every individual slider times a weight

def main(blob: b.Blob):
    move_chance = 0.8
    if rand.random() <= move_chance and blob.state == b.IDLE:
        blob.state = b.MOVING
        
        