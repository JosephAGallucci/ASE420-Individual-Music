import pygame

MELODY_START_X = 100
MELODY_CELL_SIZE = 50


def getMelodyRect(index, startY, startX=MELODY_START_X):
    return pygame.Rect(startX + (index * MELODY_CELL_SIZE), startY,
                       MELODY_CELL_SIZE, MELODY_CELL_SIZE)


def getMelodyRects(startY, startX=MELODY_START_X):
    return [getMelodyRect(i, startY, startX) for i in range(8)]


def drawMelody(startX, startY, melody, melodyIndex, screen, font):
    for i in range(8):
        if i == melodyIndex:
            pygame.draw.rect(screen, (0, 255, 0), (startX+(i*50), startY, 50, 50), width=5)
        else:
            pygame.draw.rect(screen, (0, 0, 0), (startX+(i*50), startY, 50, 50), width=5)
        noteDraw = font.render(str(melody[i]), True, (0,0,0))
        screen.blit(noteDraw, [startX+20+(i*50), startY+10])