import pygame
import sys
import behaviours
cmd = ""
output_text = None
continuous = True #returns every tick if true, otherwise returns once
tickspeed = 60 #dont set to 0. division errors
cached_cmd = "" #if its continuous we just cache the last command and repeat it every tick
def execute(cmd):
    global output_text, tickspeed, continuous
    cmd = cmd.strip()
    cmd = cmd.split(" ")    
    #every command
    #i know its a huge if tree. it does what its supposed to. sue me.
    try:
        if cmd[0] == "help": #:)
            return "help urself :)"
        
        
        elif cmd[0] == "exit" or cmd[0] == "quit":
            pygame.quit()
            sys.exit()
            
        elif cmd[0] == "cont" or cmd[0] == "continuous": #checks if it should print the output every tick or just once
            if cmd[1].lower() == "true":
                continuous = True
            elif cmd[1].lower() == "false":
                continuous = False
            else:
                raise ValueError("Invalid, use true or false")
            return f"continuous set to {continuous}"
        
        
        elif cmd[0] == "show": #shows the value of something
            if cmd[1] == "stats":
                for stat in behaviours.stats.values():
                    if stat.name == cmd[2]:
                        return stat.value
            elif cmd[1] == "incentives":
                incentives = behaviours.incentives()
                if len(incentives) == 0:
                    return "no incentives found"
                elif len(cmd) == 3:
                    if cmd[2] == "all":
                        return incentives
                else:
                    return max(incentives.values())
            elif cmd[1] == "gametick":
                return tickspeed
            elif cmd[1] == "happiness":
                return behaviours.happiness()
            elif cmd[1] == "movechance":
                return behaviours.move_chance()
            elif cmd[1] == "state":
                return behaviours.global_blob.state
            elif cmd[1] == "movespeed":
                return behaviours.global_blob.move_speed
                
        elif cmd[0] == "set": #sets the value of something
            if cmd[1] == "stats": #set a stat
                for stat in behaviours.stats.values():
                    if stat.name == cmd[2]:
                        stat.value = float(cmd[3])
                        return f"{stat.name} set to {stat.value}"
            elif cmd[1] == "gametick":
                tickspeed = int(cmd[2])
                return f"gametick set to {tickspeed}"
        else:
            return "not found"
    except Exception as e:
        return f"Error: {e}"
    
    
def main(global_font, screen, event_list):
    global cmd, output_text, cached_cmd, continuous
    font = global_font
    result = None
    if event_list is None:
        event_list = []
    for event in event_list:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                cmd = cmd[:-1]
            elif event.key == pygame.K_RETURN:
                result = execute(cmd)
                if not cmd.startswith("cont"):  #cant repeat cont continuously 
                    cached_cmd = cmd   
                cmd = ""
            elif event.key != pygame.K_BACKQUOTE: #for toggle
                cmd += event.unicode
            
    if continuous and cached_cmd != "" and result is None:
        result = execute(cached_cmd)
    input_text = font.render(f">{cmd}", True, (255, 255, 255))
    screen.blit(input_text, (10, screen.get_height() - 28))
    if output_text is None:
        output_text = font.render("Debugging..", True, (255, 255, 255))
    if result is not None:
        output_text = font.render(f"{result}", True, (255, 255, 255))
    screen.blit(output_text, output_text.get_rect())