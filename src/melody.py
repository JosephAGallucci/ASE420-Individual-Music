class Melody:
    
    def __init__(self, melody):
        self.melody = melody
        self.isPlaying = False

    def __init__(self):
        self.melody = [0, 0, 0, 0, 0, 0, 0, 0]
        self.isPlaying = False
        
    def get_melody(self):
        return self.melody

    def get_playing(self):
        return self.isPlaying

    def get_note(self, index):
        return self.melody[index]

    def edit_melody_at_index(self, index, note):
        self.melody[index] = note

    def add_note_at_index(self, index):
        self.melody[index] += 1

        if (self.get_note(index) > 7):
            self.melody[index] = 0

        if (self.get_note(index) < 0):
            self.melody[index] = 7

    def sub_note_at_index(self, index):
        self.melody[index] -= 1

        if (self.get_note(index) > 7):
            self.melody[index] = 0

        if (self.get_note(index) < 0):
            self.melody[index] = 7 

    def controlPlaying(self):
        self.isPlaying = not self.isPlaying

    def getPlaying(self):
        return self.isPlaying

    def set_index(self, index):
        self.index = index

    def save_melody(self, filename):
        with open(filename, 'w') as f:
            f.write(','.join(map(str, self.melody)))


    def load_melody(self, filename):
        with open(filename, 'r') as f:
            self.melody = list(map(int, f.read().strip().split(',')))