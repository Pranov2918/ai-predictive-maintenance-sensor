import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np

# --- Parameters ---
SAMPLE_RATE = 44100  # Hertz
DURATION = 10        # Seconds
FILENAME = "normal_motor_sound.wav"

def record_audio():
    """Records audio from the default microphone for a set duration."""
    print("Recording for {} seconds...".format(DURATION))
    
    # Record audio
    recording = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='float32')
    
    # Wait for recording to finish
    sd.wait()
    
    print("Recording finished.")
    
    # Save the recording as a WAV file
    write(FILENAME, SAMPLE_RATE, recording)
    print("File '{}' saved.".format(FILENAME))

if __name__ == "__main__":
    record_audio()