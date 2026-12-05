import pygame
import scales as s
from melody import Melody

def changeTempo(bps, event):
    if event.key == pygame.K_UP:
        bps += 0.25
    if event.key == pygame.K_DOWN:
        bps -= 0.25
    return bps

def changeScale(scaleIndex, event):
    if event.key == pygame.K_RIGHT:
        scaleIndex += 1
    if event.key == pygame.K_LEFT:
        scaleIndex -= 1
    if scaleIndex > 6:
        scaleIndex = 0
    if scaleIndex < 0:
        scaleIndex = 6
    return scaleIndex

def changeNote(Melody, event, index):
    if event.key == pygame.K_UP:
        Melody.add_note_at_index(index)
    if event.key == pygame.K_DOWN:
        Melody.sub_note_at_index(index)