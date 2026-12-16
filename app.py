import pygame
import sys
import numpy as np

import animations
import player as b
import behaviours
import objects
import debug
import elements
import gui

pygame.display.init()
pygame.font.init()
HEIGHT = 200
WIDTH = 300
FLOOR = HEIGHT // 1.4
GRAVITY = 1
TICKSPEED = 60
font = pygame.font.Font("Pixelbasel.ttf", 24)
gui_font = gui.font
debug_mode = False

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Blob")
pygame.display.set_icon(pygame.image.load("Sprites/smiley.png").convert_alpha())

blob = b.Blob((WIDTH // 2) - 16, FLOOR - 32) #to account for size of sprite
all_sprites = pygame.sprite.Group(blob)
gui_sprites = gui.gui_sprites
clock = pygame.time.Clock()
gravity_remainder = 0.0


def events(event_list):
    global running, debug_mode 
    for event in event_list:
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKQUOTE:
                debug_mode = not debug_modes
            if not debug_mode: #fix later, this is a band-aid
                if event.key == pygame.K_s:
                    if gui.current_page is not gui.pages[1]:
                        gui.current_page = gui.pages[1]
                        gui.stats_page()
                    else:
                        gui.collect_garbage()
                        gui.current_page = gui.pages[0]
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  
                if (event.pos[1] <= FLOOR) and event.pos[0] in range(5, WIDTH-5):
                    all_sprites.add(objects.create_food(*event.pos))
running = True
while running:
    screen.fill((0,0,0)) 
    blob.pos_x = float(np.clip(blob.pos_x, 0, WIDTH - blob.rect.width))
    blob.rect.x = round(blob.pos_x)    
    event_list = pygame.event.get()
    if event_list is None:
        event_list = []
    events(event_list)
    
    if debug_mode:
        debug.main(font, screen, event_list)
        
    gravity_remainder += GRAVITY
    gravity_step = int(gravity_remainder)
    gravity_remainder -= gravity_step
    for food in all_sprites:
        if isinstance(food, objects.Food):
            food.rect.bottom = min(food.rect.bottom + gravity_step, FLOOR-3)
            
    behaviours.main(blob, all_sprites, TICKSPEED)
    gui.main(blob, all_sprites, screen)
    
    all_sprites.update()
    all_sprites.draw(screen)

    gui.render_gui()

    pygame.display.flip()
    
    if not debug_mode:
        clock.tick(TICKSPEED)
    else:
        clock.tick(debug.tickspeed)
    
pygame.quit()
sys.exit()