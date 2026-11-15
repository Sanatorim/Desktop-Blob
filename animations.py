import pygame
import blob_obj as b
def load_frames(sheet, x, y, frame_width, frame_height, num_frames): 
    frames = []
    for i in range(num_frames):
        frame = sheet.subsurface(
            pygame.Rect(x + i * frame_width, y, frame_width, frame_height)
        )
        frames.append(frame)
    return frames

def update(blob):
    frames = blob.animations[blob.state]
    
    blob.current_frame += blob.animation_speed
    if blob.current_frame >= len(frames):
        blob.current_frame = 0
    frame = frames[int(blob.current_frame)]
    # Flip image if facing left
    if not blob.facing_right:
        frame = pygame.transform.flip(frame, True, False)
    blob.image = frame
    

def load_frames(filename, x, y, frame_width, frame_height, num_frames):
    sheet = pygame.image.load(filename).convert_alpha()
    frames = []
    for i in range(num_frames):
        frame = sheet.subsurface(
            pygame.Rect(x + i * frame_width, y, frame_width, frame_height)
        )
        frames.append(
            pygame.transform.scale(frame, (frame_width * 2, frame_height * 2))
        )
    return frames

def load_animations(blob):
    blob.animations[b.IDLE] = load_frames("Sprites/blob-idle.png", 0, 0, 16, 16, 2)
    blob.animations[b.MOVING] = load_frames("Sprites/blob-moving.png", 0, 0, 16, 16, 1)