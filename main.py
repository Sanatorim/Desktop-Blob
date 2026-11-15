import pygame
import sys
import animations
import blob_obj

pygame.init()
HEIGHT = 200
WIDTH = 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Blob")

blob = blob_obj.Blob(WIDTH/2, HEIGHT/2)
all_sprites = pygame.sprite.Group(blob)
clock = pygame.time.Clock()


running = True

while running:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    all_sprites.update()
    all_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
sys.exit()