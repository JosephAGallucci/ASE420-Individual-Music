import pygame

def drawMelody(startX, startY, melody, melodyIndex, screen, font):
    for i in range(8):
        if i == melodyIndex:
            pygame.draw.rect(screen, (0, 255, 0), (startX+(i*50), startY, 50, 50), width=5)
        else:
            pygame.draw.rect(screen, (0, 0, 0), (startX+(i*50), startY, 50, 50), width=5)
        noteDraw = font.render(str(melody[i]), True, (0,0,0))
        screen.blit(noteDraw, [startX+20+(i*50), startY+10])