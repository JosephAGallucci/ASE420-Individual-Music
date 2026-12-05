import pygame
from pygame import event
from melody import Melody
import note as n
import render as r
import scales as s
import ui_interact as ui

def main():
    milliseconds = 0
    bps = 1

    mainMelody = Melody()
    accompMelody = Melody()
    melodyIndex = 0
    accompIndex = 0
    melodyPlaying = False
    editMelody = False
    scaleIndex = 0

    scales = [s.CMAJ, s.DMAJ, s.EMAJ, s.FMAJ, s.GMAJ, s.AMAJ, s.BMAJ]

    pygame.mixer.pre_init(frequency=n.SAMPLE_RATE, size=-16, buffer=512, channels=2)
    pygame.init()
    clock = pygame.time.Clock()
    channel = pygame.mixer.Channel(0)
    accompChannel = pygame.mixer.Channel(1)
    channel.set_volume(0.25)
    accompChannel.set_volume(0.25)
    
    pygame.display.set_caption("Sequence")
    screen = pygame.display.set_mode((640,480))
    font = pygame.font.SysFont('Calibri', 25, True, False)
    done = False
    while not done:
        mouseX, mouseY = pygame.mouse.get_pos()
        screen.fill((255,255,255))
        #logic stuff transferring from the previous frame
        if melodyIndex > 7:
            melodyIndex = 0
        if melodyIndex < 0:
            melodyIndex = 7
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                print(editMelody)
                if mouseY >= 150 and mouseY <= 200:
                    editMelody = True
                    melodyIndex = n.editMelody(mainMelody, event, mouseX, mouseY, melodyIndex)
                elif mouseY >= 230 and mouseY <= 280:
                    editMelody = True
                    accompIndex = n.editMelody(accompMelody, event, mouseX, mouseY, accompIndex)
                else:
                    editMelody = False
            if event.type == pygame.KEYDOWN:
                if editMelody:
                    ui.changeNote(mainMelody, event, melodyIndex)
                    ui.changeNote(accompMelody, event, accompIndex)
                else:
                    bps = ui.changeTempo(bps, event)
                if event.key == pygame.K_SPACE:
                     mainMelody.controlPlaying()
                     #accompIndex = melodyIndex #sync the melodies when playing but have control over them when editing
                     mainMelody.set_index(0)
                     accompMelody.set_index(0)
                if event.key == pygame.K_s:
                    mainMelody.save_melody('main_melody.txt')
                    accompMelody.save_melody('accomp_melody.txt')
                if event.key == pygame.K_l:
                   mainMelody.load_melody('main_melody.txt')
                   accompMelody.load_melody('accomp_melody.txt')
                if not melodyPlaying:
                    scaleIndex = ui.changeScale(scaleIndex, event)
                

        text = font.render("Press S to save your melody", True, (0, 0, 0))
        loadText = font.render("Press L to load your melody", True, (0,0,0))
        instructionText = font.render("Press space to play melody", True, (0,0,0))
        screen.blit(text, [0, 0])
        screen.blit(loadText, [0,20])
        screen.blit(instructionText, [0, 40])

        r.drawMelody(100, 150, mainMelody, melodyIndex, screen, font, editMelody, mouseX, mouseY)
        r.drawMelody(100, 230, accompMelody, accompIndex, screen, font, editMelody, mouseX, mouseY)

        screen.blit(font.render(f"Scale: {scales[scaleIndex]}" , True, (0, 0, 0)), [0, 400])
        screen.blit(font.render(f"BPM: {bps*60}", True, (0, 0, 0)), [0, 420])
        

        pygame.display.flip()
        clock.tick(60)
        milliseconds += clock.get_time()
        beat = milliseconds #always measured in quarter notes
        if milliseconds >= (1000 / bps):
            milliseconds = 0
        if beat >= (1000 / bps): #500 because 1000 milliseconds = 1 second, and this is measured in 8th notes, hence, half the length of a second
            milliseconds = 0
            if mainMelody.get_playing():
                melodyIndex = (melodyIndex +1) % len(mainMelody.get_melody())
                #mainSound = pygame.mixer.Sound(n.getNote(mainMelody[melodyIndex-1], bps, 'sine', scales[scaleIndex]))
                mainSound = pygame.mixer.Sound(n.getNote(mainMelody.get_note(melodyIndex), bps, 'sine', scales[scaleIndex]))
                channel.play(mainSound)
                accompSound = pygame.mixer.Sound(n.getNote(accompMelody.get_note(melodyIndex), bps, 'sine', scales[scaleIndex]))  
                accompChannel.play(accompSound)
        #print(milliseconds)
    pygame.quit()

if __name__ == "__main__":
    main()