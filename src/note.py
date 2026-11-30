import numpy as np #for generating sine waves

SAMPLE_RATE = 44100
FREQUENCIES = [0, 261.63, 293.66, 329.63, 349.23, 392, 440, 493.88]
DURATION = 0.5

def getNote(note, bps, wave_type):
    audio_buffer = 0 #clear the buffer for the next sine wave
    total_samples = int(SAMPLE_RATE * (DURATION))
    time_axis = np.linspace(0, DURATION, total_samples, endpoint=False)
    # Calculate standard wave: sin(2 * pi * frequency * t)

    if wave_type == 'sine':
        audio_buffer = np.sin(2 * np.pi * FREQUENCIES[note] * time_axis)
    audio_buffer = np.int16(audio_buffer * 32767)
    return audio_buffer

