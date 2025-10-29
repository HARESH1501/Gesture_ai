from hand_tracker import HandTracker
import cv2

tracker = HandTracker()
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    landmarks, frame = tracker.get_hands(frame)
    cv2.imshow("Hand Tracking (cvzone)", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break
cap.release()
cv2.destroyAllWindows()

