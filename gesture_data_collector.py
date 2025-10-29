# gesture_data_collector.py
import cv2, csv, time
from cvzone.HandTrackingModule import HandDetector

detector = HandDetector(maxHands=1, detectionCon=0.7)
cap = cv2.VideoCapture(0)
filename = "gesture_data.csv"

f = open(filename, "w", newline='')
writer = csv.writer(f)
columns = [f"x{i}" for i in range(42)] + ["label"]  # 21 landmarks * 2 coords (x,y)
writer.writerow(columns)

print("🖐 Collecting Gesture Data...")
print("Type gesture label in terminal (like open_chrome, notepad, etc.)")

while True:
    success, img = cap.read()
    if not success:
        break

    hands, img = detector.findHands(img)
    if hands:
        lmList = hands[0]['lmList']
        flat = []
        for p in lmList:
            flat += p[:2]
        cv2.putText(img, "Press 's' to save gesture", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        key = cv2.waitKey(1)
        if key == ord('s'):
            label = input("Enter label: ")
            writer.writerow(flat + [label])
            print(f"✅ Saved {label}")
        elif key == ord('q'):
            break

    cv2.imshow("Data Collector", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

f.close()
cap.release()
cv2.destroyAllWindows()
print("✅ Data collection complete.")
