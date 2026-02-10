import cv2
from cvzone.HandTrackingModule import HandDetector
from cvzone.SerialModule import SerialObject
import numpy as np
import time

import serial
cap = cv2.VideoCapture(0)
detector = HandDetector(maxHands=1, detectionCon=0.7)
mySerial =serial.Serial("COM9", 9600)
while True:
    success, img = cap.read()
    hands, img = detector.findHands(img)
    if hands:
        hand = hands[0]
        lmList = hand["lmList"]
        min_dist = 90 
        max_dist = 150

        # --- Calculate Distances ---
        # Note: lmList[n][0:2] gives x,y coords
        # Thumb is special, we usually check x-distance for side movement, 
        # but for gripping, distance to index knuckle (5) or wrist (0) works.
        # Here we use distance from wrist (0) for all for simplicity.
        
        len_thumb = detector.findDistance(lmList[4][0:2], lmList[0][0:2])[0]
        len_index = detector.findDistance(lmList[8][0:2], lmList[0][0:2])[0]
        len_middle = detector.findDistance(lmList[12][0:2], lmList[0][0:2])[0]
        len_ring = detector.findDistance(lmList[16][0:2], lmList[0][0:2])[0]
        len_pinky = detector.findDistance(lmList[20][0:2], lmList[0][0:2])[0]

        # Thumb: Range 0 (Closed) to 100 (Open)
        angle_thumb = int(np.interp(len_thumb, [min_dist, max_dist], [0, 100]))
        
        # Index: Range 0 (Closed) to 110 (Open)
        angle_index = int(np.interp(len_index, [min_dist, max_dist], [0, 110]))
        
        # Middle: Range 0 (Closed) to 100 (Open)
        angle_middle = int(np.interp(len_middle, [min_dist, max_dist], [0, 100]))
        
        # Ring: Range 180 (Closed) to 70 (Open) -> NOTE INVERTED LOGIC
        # Your specific requirement: Open=70, Closed=180
        angle_ring = int(np.interp(len_ring, [min_dist, max_dist], [180, 70]))
        
        # Pinky: Range 180 (Closed) to 100 (Open) -> NOTE INVERTED LOGIC
        # Your specific requirement: Open=100, Closed=180
        angle_pinky = int(np.interp(len_pinky, [min_dist, max_dist], [180, 100]))

        angle_thumb = np.clip(angle_thumb, 0, 180)
        angle_index = np.clip(angle_index, 0, 180)
        angle_middle = np.clip(angle_middle, 0, 180)
        angle_ring = np.clip(angle_ring, 0, 180)
        angle_pinky = np.clip(angle_pinky, 0, 180)
        msg = f"${angle_thumb},{angle_index},{angle_middle},{angle_ring},{angle_pinky}\n"
        mySerial.write(msg.encode())

        # Send to Arduino
        # Format: $thumb,index,middle,ring,pinky
        #mySerial.sendData([angle_thumb, angle_index, angle_middle, angle_ring, angle_pinky])
        
        print(f"Thumb:{angle_thumb} Index:{angle_index} Mid:{angle_middle} Ring:{angle_ring} Pinky:{angle_pinky}")
        time.sleep(0.05)   # 50 ms → 20 updates/sec

    cv2.imshow("Image", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()