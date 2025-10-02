import librosa
import numpy as np
import joblib
from sklearn.preprocessing import StandardScaler

# --- Parameters ---
MODEL_FILENAME = "motor_anomaly_model.joblib"
NORMAL_FILE = "normal_motor_sound.mp3"
ABNORMAL_FILE = "abnormal_motor_sound.mp3"

def extract_features(file_path):
    """Extracts Spectral Contrast features from an audio file."""
    try:
        audio, sample_rate = librosa.load(file_path, res_type='kaiser_fast') 
        # Using Spectral Contrast instead of MFCC
        spectral_contrast = librosa.feature.spectral_contrast(y=audio, sr=sample_rate)
        features_processed = np.mean(spectral_contrast.T, axis=0)
        return features_processed
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return None

def test_model():
    """Loads the model and scaler, then tests them against audio files."""
    print(f"Loading model and scaler from: {MODEL_FILENAME}")
    model, scaler = joblib.load(MODEL_FILENAME) # Load both model and scaler
    
    print("\n--- Testing with NORMAL sound ---")
    normal_features = extract_features(NORMAL_FILE)
    if normal_features is not None:
        # Scale the new data using the loaded scaler
        scaled_features = scaler.transform(normal_features.reshape(-1, 1))
        prediction = model.predict(scaled_features)
        # Prediction: 1 means normal, -1 means anomaly
        if prediction[0] == 1:
            print("✅ RESULT: Correctly identified as NORMAL.")
        else:
            print("❌ RESULT: Incorrectly identified as an ANOMALY.")

    print("\n--- Testing with ABNORMAL sound ---")
    abnormal_features = extract_features(ABNORMAL_FILE)
    if abnormal_features is not None:
        # Scale the new data using the loaded scaler
        scaled_features = scaler.transform(abnormal_features.reshape(-1, 1))
        prediction = model.predict(scaled_features)
        # Prediction: 1 means normal, -1 means anomaly
        if prediction[0] == -1:
            print("✅ RESULT: Correctly identified as an ANOMALY.")
        else:
            print("❌ RESULT: Incorrectly identified as NORMAL.")
            
if __name__ == "__main__":
    test_model()