Hand Gesture Controlled Robotic Hand

This project controls a 5-finger robotic hand using hand gesture recognition.
Hand movements are captured using a Python (Computer Vision) script and corresponding finger angles are sent to an Arduino, which drives servo motors in real time.

📁 Project Structure
📦 Hand-Gesture-Robot
 ┣ 📜 hand.py      # Python CV code (gesture → angles)
 ┣ 📜 robotichand.ino      # Arduino servo control code
 ┣ 📜 README.md

⚙️ Hardware Used

Arduino (Uno / Nano / Mega)

5× Servo Motors (SG90 / MG90 / equivalent)

USB cable

External power source (recommended for servos)

Robotic hand (string / linkage based)

🧠 Software & Libraries
Python

Python 3.x

OpenCV

MediaPipe

PySerial

Install dependencies:

pip install opencv-python cvzone mediapipe==0.10.9 pyserial

Arduino

Arduino IDE

Servo.h library (built-in)

🔁 Working Principle

Python detects finger distances using computer vision.

Finger distances are mapped to servo angles.

Angles are sent via Serial communication in the format:

$thumb,index,middle,ring,pinky


Arduino reads the values and drives each servo accordingly.

Servo offsets and limits are tuned on the Arduino side for accurate finger closure.

🔧 Servo Calibration

Each finger has different mechanical limits.
Offsets and angle constraints are applied in the Arduino code to ensure:

Full finger closure

No servo stalling or overheating

Fine-tuning can be done by adjusting:

servo.write(constrain(angle + offset, 0, 180));

▶️ How to Run
Step 1: Arduino

Upload robotic_hand.ino

Set correct servo pin connections

Open Serial Monitor (9600 baud) for testing

Step 2: Python

Connect Arduino via USB

Update correct COM port in hand.py

Run:

python hand.py

⚠️ Notes

Use an external power supply for servos.

Do not force servos beyond mechanical limits.

Tune offsets carefully to avoid damage.

🚀 Future Improvements

Wireless control (ESP32 / Bluetooth / Wi-Fi)

Gesture classification (rock, fist, pinch, etc.)

Force feedback

ROS integration

👤 Author

Anany
Electronics & Communication Engineering
Robotics | Embedded Systems | AI
