/*
  Predictive Maintenance Alert System
  This sketch waits for a specific character ('A') to be sent over the serial port.
  When 'A' is received, it flashes the ON-BOARD LED for 2 seconds.
  This version uses the specific pin number (2) for the on-board LED.
*/

// Use the specific pin number for the built-in LED, which is GPIO 2.
#define ALERT_PIN 2

void setup() {
  // Start the serial communication at a speed of 115200 bits per second (baud).
  Serial.begin(115200);
  
  // Set the ALERT_PIN (pin 2) as an output pin.
  pinMode(ALERT_PIN, OUTPUT);
  
  // Ensure the LED is turned off when the program starts.
  digitalWrite(ALERT_PIN, LOW);
  
  Serial.println("ESP32 Alert System Initialized (Using On-Board LED). Waiting for command...");
}

void loop() {
  // Check if there is any data available to read from the USB port.
  if (Serial.available() > 0) {
    
    // Read the incoming byte of data.
    char incomingData = Serial.read();

    // Check if the received data is the character 'A' (for Alert).
    if (incomingData == 'A') {
      
      // Print a message to the Serial Monitor for debugging.
      Serial.println("Alert command 'A' received! Flashing On-Board LED.");
      
      // Turn the on-board LED ON.
      digitalWrite(ALERT_PIN, HIGH);
      
      // Wait for 2000 milliseconds (2 seconds).
      delay(2000);
      
      // Turn the on-board LED OFF.
      digitalWrite(ALERT_PIN, LOW);
    }
  }
}