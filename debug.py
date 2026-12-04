import pygame
cmd = ""
def main(font, screen, event_list):
    global cmd
    if event_list is None:
        event_list = []
    for event in event_list:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                cmd = cmd[:-1]
            elif event.key == pygame.K_RETURN:
                cmd = ""
                pass
            else:
                cmd += event.unicode
                
    prompt = font.render(f">{cmd}", True, (255, 255, 255))
    screen.blit(prompt, (10, screen.get_height() - 28))
    text = font.render(f"debugging", True, (255, 255, 255))
    screen.blit(text, text.get_rect())