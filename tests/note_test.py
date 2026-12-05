import pytest
import numpy as np

def test_waveform_generation():
    # Test that the waveform generation function returns a numpy array of the correct length
    from src.note import getNote, SAMPLE_RATE
    frequencyTest = 261.63  # First note of the C scale
    duration = 1.0   # 1 second
    waveform = getNote(frequencyTest, duration, 'sine', 'CMAJ')
    
    assert isinstance(waveform, np.ndarray), "Waveform should be a numpy array"
    assert len(waveform) == int(SAMPLE_RATE * duration), "Waveform length should match sample rate and duration"

