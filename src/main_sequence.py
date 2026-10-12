import pygame
import numpy as np #for generating sine waves

SAMPLE_RATE = 44100
FREQUENCIES = [0, 261.63, 293.66, 329.63, 349.23, 392, 440, 493.88]
DURATION = 0.5

def getNote(note, bps):
    total_samples = int(SAMPLE_RATE * (DURATION * bps))
    time_axis = np.linspace(0, DURATION, total_samples, endpoint=False)
    # Calculate standard wave: sin(2 * pi * frequency * t)
    audio_buffer = np.sin(2 * np.pi * FREQUENCIES[note] * time_axis).astype(np.float32)

    return audio_buffer

def main():
    milliseconds = 0
    bps = 1

    tempMelody = [0, 1, 2, 3, 4, 5, 6, 7] #it's my project i do not care i will use camelCase for most of this
    melodyIndex = 0
    melodyPlaying = False

    pygame.mixer.pre_init(frequency=44100, size=32, buffer=512, channels=1)
    pygame.init()
    clock = pygame.time.Clock()
    
    pygame.display.set_caption("Sequence")
    screen = pygame.display.set_mode((640,480))
    font = pygame.font.SysFont('Calibri', 25, True, False)
    done = False
    while not done:
        screen.fill((255,0,0))
        #logic stuff transferring from the previous frame
        if melodyIndex > 3:
            melodyIndex = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    bps += 0.0625
                if event.key == pygame.K_DOWN and bps >= 0.5:
                    bps -= 0.0625
                if event.key == pygame.K_SPACE:
                    melodyPlaying = not melodyPlaying

        #play audio
        channel = pygame.mixer.Channel(0)
        sound = pygame.mixer.Sound(getNote(melodyIndex, bps))
        if melodyPlaying:
            channel.stop()
            channel.play(sound)
            channel.set_volume(0.25)
        else:
            channel.stop()
        #pygame.time.wait(int(sound.get_length() * 1000))

        text = font.render("BPM: " +  str(bps * 60), True, (0, 0, 0))
        instructionText = font.render("Press space to play melody", True, (0,0,0))
        currentMelodyBit = font.render(str(tempMelody[melodyIndex]), True, (0,0,0))
        screen.blit(text, [0, 0])
        screen.blit(instructionText, [0, 20])
        screen.blit(currentMelodyBit, [0,40])
        sound.play()
        #screen.blit(currentMelodyBit, [0, 20])
        pygame.display.flip()
        clock.tick(60)
        milliseconds += clock.get_time()
        beat = milliseconds #always measured in quarter notes
        if milliseconds >= (1000 / bps):
            milliseconds = 0
        if beat >= (1000 / bps): #500 because 1000 milliseconds = 1 second, and this is measured in 8th notes, hence, half the length of a second
            milliseconds = 0
            if melodyPlaying:
                melodyIndex += 1
        #print(milliseconds)
    pygame.quit()

if __name__ == "__main__":
    main()