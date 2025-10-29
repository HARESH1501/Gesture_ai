import cv2, mediapipe as mp

class HandTracker:
    def __init__(self, detection_conf=0.7):
        self.hands = mp.solutions.hands.Hands(min_detection_confidence=detection_conf)
        self.mp_draw = mp.solutions.drawing_utils

    def get_hands(self, frame, draw=True):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb)
        landmarks = []
        if results.multi_hand_landmarks:
            for hand in results.multi_hand_landmarks:
                if draw: self.mp_draw.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS)
                for id, lm in enumerate(hand.landmark):
                    h, w, _ = frame.shape
                    landmarks.append((int(lm.x*w), int(lm.y*h)))
        return landmarks, frame
