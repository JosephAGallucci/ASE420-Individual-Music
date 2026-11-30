import pygame
import note as n
import render as r

def save_melody(melody):
    file = open("melody.txt", "w")
    file.write(str(melody))
    file.close()

def load_melody():
    file = open("melody.txt", "r")
    melody = file.read()
    #return melody

def main():
    milliseconds = 0
    bps = 2

    tempMelody = [0, 0, 0, 0, 0, 0, 0, 0] #it's my project i do not care i will use camelCase for most of this
    accompMelody = [1, 0, 0, 0, 0, 0, 0, 0]
    melodyIndex = 0
    melodyPlaying = False

    pygame.mixer.pre_init(frequency=n.SAMPLE_RATE, size=-16, buffer=512, channels=2)
    pygame.init()
    clock = pygame.time.Clock()
    channel = pygame.mixer.Channel(0)
    accompChannel = pygame.mixer.Channel(1)
    
    pygame.display.set_caption("Sequence")
    screen = pygame.display.set_mode((640,480))
    font = pygame.font.SysFont('Calibri', 25, True, False)
    done = False
    while not done:
        screen.fill((255,0,0))
        #logic stuff transferring from the previous frame
        if melodyIndex > 7:
            melodyIndex = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    tempMelody[melodyIndex] += 1
                    if tempMelody[melodyIndex] > 7:
                        tempMelody[melodyIndex] = 0
                if event.key == pygame.K_DOWN:
                    tempMelody[melodyIndex] -= 1
                    if tempMelody[melodyIndex] < 0:
                        tempMelody[melodyIndex] = 7
                if event.key == pygame.K_SPACE:
                    melodyPlaying = not melodyPlaying
                    melodyIndex = 0 #restart melody from the beginning
                if event.key == pygame.K_s:
                    save_melody(tempMelody)
                if event.key == pygame.K_l:
                    tempMelody = load_melody()

                if not melodyPlaying:
                    if event.key == pygame.K_RIGHT:
                        melodyIndex += 1
                    if event.key == pygame.K_LEFT:
                        melodyIndex -= 1


        #play audio
        
        sound = pygame.mixer.Sound(n.getNote(tempMelody[melodyIndex], bps, 'sine'))
        accompSound = pygame.mixer.Sound(n.getNote(accompMelody[melodyIndex], bps, 'sine'))
        if melodyPlaying:
            channel.stop()
            channel.play(sound)
            accompChannel.stop()
            accompChannel.play(accompSound)
            channel.set_volume(0.25)
            accompChannel.set_volume(0.25)
        else:
            channel.stop()
            accompChannel.stop()
        #pygame.time.wait(int(sound.get_length()) * 500)
        #print (tempMelody)
        text = font.render("Press S to save your melody", True, (0, 0, 0))
        loadText = font.render("Press L to load your melody", True, (0,0,0))
        instructionText = font.render("Press space to play melody", True, (0,0,0))
        #instTextTwo = font.render("Press left and right to move position, press up or down to change the note", True, (0,0,0))
        screen.blit(text, [0, 0])
        screen.blit(loadText, [0,20])
        screen.blit(instructionText, [0, 40])
        #screen.blit(instTextTwo, [0, 60])

        r.drawMelody(100, 150, tempMelody, melodyIndex, screen, font)
        r.drawMelody(100, 230, accompMelody, melodyIndex, screen, font)
        
        # for i in range(8):
        #     if i == melodyIndex:
        #         pygame.draw.rect(screen, (0, 255, 0), (100+(i*50), 150, 50, 50), width=5)
        #     else:
        #         pygame.draw.rect(screen, (0, 0, 0), (100+(i*50), 150, 50, 50), width=5)
        #     noteDraw = font.render(str(tempMelody[i]), True, (0,0,0))
        #     screen.blit(noteDraw, [120+(i*50), 160])

        # for i in range(8):
        #     if i == melodyIndex:
        #         pygame.draw.rect(screen, (0, 255, 0), (100+(i*50), 230, 50, 50), width=5)
        #     else:
        #         pygame.draw.rect(screen, (0, 0, 0), (100+(i*50), 230, 50, 50), width=5)
        #     noteDraw = font.render(str(accompMelody[i]), True, (0,0,0))
        #     screen.blit(noteDraw, [120+(i*50), 240])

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