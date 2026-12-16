import pygame
import elements
import objects
import behaviours

pygame.font.init()
global_blob = None
global_sprites = None
global_screen = None
gui_sprites = pygame.sprite.Group()
gui_texts = []
happiness_bar = None
happiness_icon = None
font = pygame.font.Font("Pixelbasel.ttf", 24)
HEIGHT = 200
WIDTH = 300 #maybe update later to import this from app.py
PADDING_X = 10
PADDING_ROW = 20
cached_y = 0

pages = [None, "Stats"]
current_page = pages[0]

def collect_garbage():
    gui_sprites.empty()
    gui_texts.clear()

def stats_page():
    global global_sprites
    collect_garbage()
    y = 10 #padding
    page_overlay = pygame.Surface((WIDTH, HEIGHT))
    page_overlay.fill((0,0,0))
    for stat in behaviours.stats.values():
        new_bar = elements.Bar(PADDING_X, y)
        new_bar.stat = stat
        new_bar.update()
        gui_sprites.add(new_bar)

        label = elements.Text(stat.name, font, new_bar.rect.right + PADDING_X, y)
        gui_texts.append(label)        
        y += PADDING_ROW
    return page_overlay

def draw_happiness_bar():
    global global_blob, global_sprites, happiness_bar, happiness_icon
    mouse_pos = pygame.mouse.get_pos()
    blob_x = global_blob.rect.x
    blob_y = global_blob.rect.y
    if current_page is None:
        if happiness_bar is None:
            happiness_bar = elements.Bar(blob_x, blob_y-20)
        if happiness_bar not in gui_sprites:
            gui_sprites.add(happiness_bar)
        if happiness_icon is None:
            happiness_icon = objects.Obj(str(id(happiness_icon)), "Sprites/smiley.png")
            happiness_icon.image = pygame.transform.scale_by(happiness_icon.image, 2)
            happiness_icon.rect = happiness_icon.image.get_rect()
        if happiness_icon not in gui_sprites:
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

def page_data():
    global current_page, pages
    if current_page is pages[0]:
        return None
    elif current_page is pages[1]:
        return stats_page()

def render_gui():
    global global_screen, gui_texts
    screen = global_screen

    page_overlay = page_data()
    if page_overlay is not None:
        screen.blit(page_overlay, (0, 0))
    for text in gui_texts:
        text.render_self(screen)
    gui_sprites.draw(screen)


def main(blob, sprite_sheet, screen):
    global global_blob, global_sprites, global_screen
    global_blob = blob
    global_sprites = sprite_sheet
    global_screen = screen
    
    for i in global_sprites:
        if isinstance(i, elements.Bar):
            if i.stat is not None:
                i.update()
    
    draw_happiness_bar()