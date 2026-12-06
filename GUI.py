import pygame
import elements
import behaviours

global_blob = None
global_sprites = None
happiness_bar = None
happiness_icon = None
def draw_happiness_bar():
    global global_blob, global_sprites, happiness_bar
    mouse_pos = pygame.mouse.get_pos()
    blob_x = global_blob.rect.x
    blob_y = global_blob.rect.y
    if happiness_bar is None:
        happiness_bar = elements.Bar(blob_x, blob_y-20)
        global_sprites.add(happiness_bar)
    happiness_bar.rect.x = blob_x
    happiness_bar.rect.y = blob_y - 20
    happiness_bar.update(behaviours.happiness())
    visible = global_blob.rect.collidepoint(pygame.mouse.get_pos())
    happiness_bar.image.set_alpha(255 if visible else 0)

def main(blob, sprite_sheet):
    global global_blob, global_sprites
    global_blob = blob
    global_sprites = sprite_sheet
    
    for i in global_sprites:
        if isinstance(i, elements.Bar):
            if i.stat is not None:
                i.update()
    
    draw_happiness_bar()