#include <Servo.h>

#define NUM_OF_VALS 5
#define DIGITS_PER_VAL 3

Servo thumb;
Servo index;
Servo middle;
Servo ring;
Servo pinky;

int valsRec[NUM_OF_VALS];
int stringLength = NUM_OF_VALS * DIGITS_PER_VAL + NUM_OF_VALS + 1; //$00000000000000000
int counter = 0;
bool counterStart = false;
String receivedString;

void setup() {
  Serial.begin(9600);
  
  // Attach your servos to pins (CHANGE THESE PINS to match your wiring)
  thumb.attach(10);
  index.attach(3);
  middle.attach(5);
  ring.attach(6);
  pinky.attach(9);
  
  // Set initial home position
  homePosition();
  delay(1000);
}

void homePosition() {
  index.write(110);
  middle.write(100);
  ring.write(70);
  pinky.write(100);
  thumb.write(100);
}

void receiveData() {
  while (Serial.available()) {
    char c = Serial.read();
    
    if (c == '$') {
      counterStart = true;
      counter = 0;
      receivedString = "";
    } else if (counterStart) {
      if (counter < stringLength) {
        receivedString = String(receivedString + c);
        counter++;
      }
      if (counter >= stringLength) {
        // Parse the string "$100110090070100" format
        for (int i = 0; i < NUM_OF_VALS; i++) {
          int num = (i * DIGITS_PER_VAL) + i + 1; // logic for comma separation
           // Simplification for CVZone format "$110,100,070,100,100"
           // We will rely on Serial.parseInt() for easier parsing below instead of complex string manipulation
        }
        counterStart = false;
      }
    }
  }
}

// Simpler parsing method for the loop
void loop() {
  if (Serial.available() > 0) {
    if (Serial.read() == '$') { // Expecting start char '$'
      int v1 = Serial.parseInt(); // Thumb
      int v2 = Serial.parseInt(); // Index
      int v3 = Serial.parseInt(); // Middle
      int v4 = Serial.parseInt(); // Ring
      int v5 = Serial.parseInt(); // Pinky

      // Write specific constraints
      // Note: We receive data in order: Thumb, Index, Middle, Ring, Pinky
      thumb.write(v1);
      index.write(v2);
      middle.write(v3);
      ring.write(v4);
      pinky.write(v5);
    }
  }
}