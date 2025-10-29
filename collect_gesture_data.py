import cv2, csv, os, time
import numpy as np
from cvzone.HandTrackingModule import HandDetector

gestures = ["open_chrome", "notepad", "playpause", "screenshot"]
detector = HandDetector(maxHands=1, detectionCon=0.7)
cap = cv2.VideoCapture(0)

data_file = "gesture_data.csv"
if not os.path.exists(data_file):
    with open(data_file, "w", newline="") as f:
        csv.writer(f).writerow(["label"] + [f"x{i}" for i in range(21)] + [f"y{i}" for i in range(21)])

for gesture in gestures:
    print(f"\nShow gesture for: {gesture} (Starting in 3 seconds...)")
    time.sleep(3)
    print("Recording now... Hold your gesture steady!")
    collected = 0
    while collected < 80:
        success, img = cap.read()
        if not success: break
        hands, img = detector.findHands(img)
        if hands:
            lmList = hands[0]["lmList"]
            flat = []
            for p in lmList: flat += p[:2]
            with open(data_file, "a", newline="") as f:
                csv.writer(f).writerow([gesture] + flat)
            collected += 1
            cv2.putText(img, f"{gesture}: {collected}/80", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow("Collect Gesture Data", img)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()
print("✅ Data collection completed! Saved as gesture_data.csv")
