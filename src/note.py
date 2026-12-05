import numpy as np #for generating sine waves
import pygame
import render

SAMPLE_RATE = 44100

def getNote(note, bps, wave_type, scale):
    audio_buffer = 0 #clear the buffer for the next sine wave
    total_samples = int(SAMPLE_RATE / bps) #calculate the total number of samples for the given duration and beats per second
    time_axis = np.arange(total_samples) / SAMPLE_RATE
    # Calculate standard wave: sin(2 * pi * frequency * t)

    if wave_type == 'sine':
        audio_buffer = np.sin(2 * np.pi * scale[note] * time_axis)
    audio_buffer = np.int16(audio_buffer * 32767)
    return audio_buffer

def save_melody(melody):
    file = open("melody.txt", "w")
    file.write(str(melody))
    file.close()

def editMelody(melody, event, mouseX, mouseY, index):
    if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
        return index

    for startY in (150, 230):
        for i, rect in enumerate(render.getMelodyRects(startY)):
            if rect.collidepoint(mouseX, mouseY):
                return i
    return index