# AI Predictive Maintenance Sensor

This project uses a machine learning model to detect anomalies in motor sounds. A Python script running on a PC analyzes audio (either from a live microphone or pre-recorded files) and triggers a physical alert on an ESP32 board if an anomaly is detected.

## Project Components

### 1. Python AI (`/python_code`)
* **Feature Extraction:** Uses the `librosa` library to extract 'Spectral Contrast' features from audio.
* **AI Model:** A `One-Class SVM` model is trained using `scikit-learn` to learn the signature of a "normal" motor sound.
* **Functionality:** Scripts are included for training the model from a sound file and for real-time monitoring via a microphone.

### 2. ESP32 Alert System (`/esp32_code`)
* **Hardware:** An ESP32 development board.
* **Functionality:** The Arduino sketch listens for a command ('A') sent over the USB serial port. Upon receiving the command, it flashes the on-board LED as a physical alert.

## How to Use
1.  **Hardware Setup:** Upload the sketch from the `/esp32_code` folder to your ESP32.
2.  **Software Setup:** Install the required Python libraries (`librosa`, `scikit-learn`, `pyserial`, `sounddevice`).
3.  **Train the Model:** Place a sound file of a "normal" motor (e.g., `normal_motor_sound.mp3`) in the `/python_code` folder and run `train_model.py`.
4.  **Run in Real-Time:** Connect the ESP32 and run `monitor_motor.py` to start live anomaly detection.