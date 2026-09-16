import pygame

def main():
    milliseconds = 0
    bps = 1

    tempMelody = [0, 1, 2, 3, 4, 5, 6, 7] #it's my project i do not care i will use camelCase for most of this
    melodyIndex = 0
    
    pygame.init()
    clock = pygame.time.Clock()
    pygame.mixer.init()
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

        text = font.render("BPM: " +  str(bps * 60), True, (0, 0, 0))
        currentMelodyBit = font.render(str(tempMelody[melodyIndex]), True, (0,0,0))
        screen.blit(text, [0, 0])
        screen.blit(currentMelodyBit, [0, 20])
        pygame.display.flip()
        clock.tick(60)
        milliseconds += clock.get_time()
        beat = milliseconds #always measured in quarter notes
        if milliseconds >= (1000 / bps):
            milliseconds = 0
        if beat >= (1000 / bps): #500 because 1000 milliseconds = 1 second, and this is measured in 8th notes, hence, half the length of a second
            milliseconds = 0
            melodyIndex += 1
        print(milliseconds)
    pygame.quit()

if __name__ == "__main__":
    main()