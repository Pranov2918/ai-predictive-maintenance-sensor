import librosa
import numpy as np
import joblib
from sklearn.svm import OneClassSVM
from sklearn.preprocessing import StandardScaler

# --- Parameters ---
AUDIO_FILE = "normal_motor_sound.mp3"
MODEL_FILENAME = "motor_anomaly_model.joblib"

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

def train_model():
    """Trains a OneClassSVM model on the normal audio data."""
    print(f"Extracting features from '{AUDIO_FILE}'...")
    features = extract_features(AUDIO_FILE)
    
    if features is not None:
        # OneClassSVM is sensitive to the scale of data, so we reshape and scale it
        scaler = StandardScaler()
        scaled_features = scaler.fit_transform(features.reshape(-1, 1))

        print("Training One-Class SVM model...")
        # Create and train the OneClassSVM model
        # The `nu` parameter is an estimate of the proportion of outliers in the data.
        model = OneClassSVM(nu=0.1, kernel="rbf", gamma="auto")
        model.fit(scaled_features)
        
        print("Model training complete.")
        
        # We need to save both the model and the scaler
        joblib.dump((model, scaler), MODEL_FILENAME)
        print(f"Model and scaler saved to '{MODEL_FILENAME}'.")

if __name__ == "__main__":
    train_model()