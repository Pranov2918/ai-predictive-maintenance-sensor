import sounddevice as sd
import numpy as np
import librosa
import joblib
import serial
import time
from sklearn.preprocessing import StandardScaler

# --- Parameters ---
MODEL_FILENAME = "motor_anomaly_model.joblib"
SAMPLE_RATE = 44100
CHUNK_SIZE = SAMPLE_RATE * 2 # Analyze 2 seconds of audio at a time

# --- ✏️ IMPORTANT: UPDATE THIS TO YOUR ESP32's COM PORT ---
ESP32_COM_PORT = 'COM5' # Find this in the Arduino IDE (e.g., 'COM3', '/dev/ttyUSB0')
# ----------------------------------------------------

def extract_features(audio_chunk, sample_rate):
    """Extracts Spectral Contrast features from a chunk of audio."""
    try:
        spectral_contrast = librosa.feature.spectral_contrast(y=audio_chunk, sr=sample_rate)
        features_processed = np.mean(spectral_contrast.T, axis=0)
        return features_processed
    except Exception as e:
        print(f"Error extracting features: {e}")
        return None

def main():
    print("Loading model and scaler...")
    model, scaler = joblib.load(MODEL_FILENAME) # Load both the model and the scaler
    
    # Connect to the ESP32
    try:
        esp32 = serial.Serial(ESP32_COM_PORT, 115200, timeout=1)
        time.sleep(2) # Wait for the connection to establish
        print(f"Successfully connected to ESP32 on {ESP32_COM_PORT}")
    except serial.SerialException as e:
        print(f"Error: Could not connect to ESP32 on {ESP32_COM_PORT}. Please check the port.")
        print(e)
        return

    print("\n🚀 Starting live monitoring... Press Ctrl+C to stop.")
    
    try:
        # This function will be called for each new audio chunk
        def audio_callback(indata, frames, time, status):
            if status:
                print(status)
            
            audio_chunk = indata.flatten()
            
            features = extract_features(audio_chunk, SAMPLE_RATE)
            if features is not None:
                # Scale the new data using the loaded scaler
                scaled_features = scaler.transform(features.reshape(-1, 1))
                prediction = model.predict(scaled_features)
                
                # Prediction: 1 means normal, -1 means anomaly
                if prediction[0] == -1:
                    print("🚨 ANOMALY DETECTED! Sending alert to ESP32...")
                    esp32.write(b'A') # Send the 'A' character to trigger the alert
                else:
                    print("✅ Normal sound detected.")

        # Start listening to the microphone
        with sd.InputStream(callback=audio_callback, samplerate=SAMPLE_RATE, channels=1, blocksize=CHUNK_SIZE):
            while True:
                time.sleep(1) # Keep the script running

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        esp32.close()
        print("ESP32 connection closed.")

if __name__ == "__main__":
    main()