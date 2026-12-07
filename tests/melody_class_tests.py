import pytest
from melody import Melody

def test_melody_initialization():
    melody = Melody()
    assert melody.get_melody() == [0, 0, 0, 0, 0, 0, 0, 0], "Melody should initialize with all notes set to 0"
    assert melody.get_playing() == False, "Melody should not be playing upon initialization"

def test_add_note_at_index():
    melody = Melody()
    melody.add_note_at_index(0)
    assert melody.get_note(0) == 1, "Adding a note at index 0 should increment the note value to 1"
    
    melody.add_note_at_index(0)
    assert melody.get_note(0) == 2, "Adding a note at index 0 again should increment the note value to 2"

def test_save_melody():
    melody = Melody()
    melody.add_note_at_index(0)
    melody.add_note_at_index(1)
    melody.save_melody('test_melody.txt')
    
    with open('test_melody.txt', 'r') as f:
        content = f.read().strip()
    
    assert content == '1,1,0,0,0,0,0,0', "Saved melody should match the expected string representation"

def test_load_melody():
    test_melody = Melody([1,2,3,4,5,6,7,0])

    test_melody.save_melody('test_load_melody.txt')
    loaded_melody = Melody()
    loaded_melody.load_melody('test_load_melody.txt')
    assert loaded_melody.get_melody() == test_melody.get_melody(), "Loaded melody should match the saved melody"