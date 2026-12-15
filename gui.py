import pygame
import elements
import objects
import behaviours

global_blob = None
global_sprites = None
gui_sprites = pygame.sprite.Group()
happiness_bar = None
happiness_icon = None
def draw_happiness_bar():
    global global_blob, global_sprites, happiness_bar, happiness_icon
    mouse_pos = pygame.mouse.get_pos()
    blob_x = global_blob.rect.x
    blob_y = global_blob.rect.y
    if happiness_bar is None:
        happiness_bar = elements.Bar(blob_x, blob_y-20)
        gui_sprites.add(happiness_bar)
    if happiness_icon is None:
        happiness_icon = objects.Obj(str(id(happiness_icon)), "Sprites/smiley.png")
        happiness_icon.image = pygame.transform.scale_by(happiness_icon.image, 2)
        happiness_icon.rect = happiness_icon.image.get_rect()
        gui_sprites.add(happiness_icon)
    happiness_bar.rect.x = blob_x
    happiness_bar.rect.y = blob_y - 15
    happiness_icon.rect.x = happiness_bar.rect.x - 20
    happiness_icon.rect.y = happiness_bar.rect.y 
    happiness = max(0, min(100, behaviours.happiness()))
    happiness_bar.update(happiness)
    visible = global_blob.rect.collidepoint(pygame.mouse.get_pos())
    happiness_bar.image.set_alpha(255 if visible else 0)
    happiness_icon.image.set_alpha(255 if visible else 0)

def main(blob, sprite_sheet):
    global global_blob, global_sprites
    global_blob = blob
    global_sprites = sprite_sheet
    
    for i in global_sprites:
        if isinstance(i, elements.Bar):
            if i.stat is not None:
                i.update()
    
    draw_happiness_bar()