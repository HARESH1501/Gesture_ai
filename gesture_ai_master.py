# =============================================================
# ✋ GESTURE AI MASTER - Optimized & Structured Version
# Modes: Volume | Mouse | Game | Custom | Alphabet Writer
# =============================================================

import os, sys, cv2, time, argparse, warnings, numpy as np, pyautogui
import mediapipe as mp, cvzone
from cvzone.HandTrackingModule import HandDetector
from pycaw.pycaw import AudioUtilities
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
warnings.filterwarnings("ignore")
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

# =============================================================
# 🔧 Helper Function
# =============================================================
def calc_distance(p1, p2):
    return np.linalg.norm(np.array(p1) - np.array(p2))

# =============================================================
# 1️⃣ Volume Control Mode
# =============================================================
def volume_mode():
    from pycaw.pycaw import IAudioEndpointVolume
    try:
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
    except Exception as e:
        print("⚠️ Audio interface not available:", e)
        return

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    detector = HandDetector(maxHands=1, detectionCon=0.7)
    print("🎚️ Volume Control Active — Press 'q' to quit")

    while True:
        success, img = cap.read()
        if not success: break
        img = cv2.resize(img, (480, 360))
        hands, img = detector.findHands(img)
        if hands:
            length = calc_distance(hands[0]['lmList'][4][:2], hands[0]['lmList'][8][:2])
            volume.SetMasterVolumeLevel(np.interp(length, [20, 200], [-65, 0]), None)
        cv2.imshow("Volume Control", img)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release(); cv2.destroyAllWindows()

# =============================================================
# 2️⃣ Mouse Control Mode
# =============================================================
def mouse_mode():
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    detector = HandDetector(maxHands=1, detectionCon=0.7)
    screenW, screenH = pyautogui.size()
    smooth, plocX, plocY = 6, 0, 0
    print("🖱️ Mouse Control Active — Press 'q' to quit")

    while True:
        success, img = cap.read()
        if not success: break
        img = cv2.resize(img, (480, 360))
        hands, img = detector.findHands(img)
        if hands:
            lmList = hands[0]['lmList']
            fingers = detector.fingersUp(hands[0])
            x1, y1 = lmList[8][0], lmList[8][1]

            if fingers[1] == 1 and fingers[2] == 0:
                cx = np.interp(x1, [100, 540], [0, screenW])
                cy = np.interp(y1, [100, 380], [0, screenH])
                clocX = plocX + (cx - plocX) / smooth
                clocY = plocY + (cy - plocY) / smooth
                pyautogui.moveTo(screenW - clocX, clocY)
                plocX, plocY = clocX, clocY

            if fingers[1] == 1 and fingers[2] == 1:
                pyautogui.click()
                time.sleep(0.15)

        cv2.imshow("Mouse Control", img)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release(); cv2.destroyAllWindows()

# =============================================================
# 3️⃣ Gesture Game Mode
# =============================================================
def game_mode():
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    detector = HandDetector(maxHands=1, detectionCon=0.7)
    x, y, spd = 300, 240, 25
    print("🎮 Gesture Game Active — Press 'q' to quit")

    while True:
        success, img = cap.read()
        if not success: break
        img = cv2.resize(img, (480, 360))
        hands, img = detector.findHands(img)

        if hands:
            fingers = detector.fingersUp(hands[0])
            if fingers == [0,1,0,0,0]: y = max(30, y - spd)
            elif fingers == [0,0,1,0,0]: y = min(450, y + spd)
            elif fingers == [0,1,1,0,0]: x = min(600, x + spd)
            elif fingers == [0,1,1,1,0]: x = max(30, x - spd)

        cv2.circle(img, (x, y), 35, (255, 0, 0), -1)
        cv2.putText(img, "Gesture Game", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
        cv2.imshow("Gesture Game", img)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release(); cv2.destroyAllWindows()

# =============================================================
# 4️⃣ Custom Gesture Control Mode
# =============================================================
def custom_mode():
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    detector = HandDetector(maxHands=1, detectionCon=0.7)
    print("🖐 Custom Gesture Control Active\n👉 [2 fingers] Chrome\n👉 [1 finger] Notepad\n👉 [All fingers] Play/Pause\n👉 [0 fingers] Screenshot\n'q' to quit.")

    while True:
        success, img = cap.read()
        if not success: break
        img = cv2.resize(img, (480, 360))
        hands, img = detector.findHands(img)
        if hands:
            fingers = detector.fingersUp(hands[0])
            if fingers == [0,1,1,0,0]:
                os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
                print("🌐 Chrome opened"); time.sleep(1)
            elif fingers == [0,1,0,0,0]:
                os.startfile("C:\\Windows\\System32\\notepad.exe")
                print("📝 Notepad opened"); time.sleep(1)
            elif fingers == [1,1,1,1,1]:
                pyautogui.press("space"); print("🎵 Play/Pause toggled"); time.sleep(0.5)
            elif fingers == [0,0,0,0,0]:
                save_path = os.path.join(os.path.expanduser("~"), "Desktop", "hand_shot.png")
                pyautogui.screenshot(save_path)
                print(f"📸 Screenshot saved: {save_path}"); time.sleep(0.8)

        cv2.imshow("Custom Commands", img)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release(); cv2.destroyAllWindows()

# =============================================================
# 5️⃣ Alphabet Writer Mode
# =============================================================
def alphabet_writer():
    from tensorflow.keras.models import load_model
    from tensorflow.keras.preprocessing import image

    if not os.path.exists("alphabet_model.h5"):
        print("⚠️ Model 'alphabet_model.h5' missing — run training first."); return

    model = load_model("alphabet_model.h5", compile=False)
    mpHands = mp.solutions.hands; hands = mpHands.Hands()
    mpDraw = mp.solutions.drawing_utils
    canvas = np.zeros((480, 640, 3), np.uint8)
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    drawing, points, word = False, [], ""
    print("✍️ Alphabet Writer Active\n's' start, 'e' end & predict, 'c' clear, 'q' quit")

    while True:
        success, img = cap.read()
        if not success: break
        img = cv2.flip(cv2.resize(img, (480, 360)), 1)
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        if result.multi_hand_landmarks:
            for handLms in result.multi_hand_landmarks:
                lmList = [(int(lm.x * 480), int(lm.y * 360)) for lm in handLms.landmark]
                mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)
                if lmList:
                    ix, iy = lmList[8]
                    cv2.circle(img, (ix, iy), 8, (255, 0, 255), cv2.FILLED)
                    if drawing:
                        points.append((ix, iy))
                        for i in range(1, len(points)):
                            cv2.line(canvas, points[i-1], points[i], (255, 255, 255), 5)

        # ✅ Resize canvas to match img (Fixes mismatch error)
        canvas = cv2.resize(canvas, (img.shape[1], img.shape[0]))
        img = cv2.addWeighted(img, 0.7, canvas, 0.3, 0)

        cv2.putText(img, "Word: " + word, (10, 340),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)
        cv2.imshow("Alphabet Writer", img)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'): drawing = True
        elif key == ord('e'):
            drawing = False
            if len(points) > 0:
                cv2.imwrite("letter.png", canvas)
                img2 = image.load_img("letter.png", target_size=(28, 28), color_mode="grayscale")
                x = np.expand_dims(image.img_to_array(img2), axis=0) / 255.0
                alphabet = chr(np.argmax(model.predict(x)) + 65)
                word += alphabet; print(f"🅰️ Predicted: {alphabet}")
            canvas[:] = 0; points.clear()
        elif key == ord('c'): word = ""; canvas[:] = 0; points.clear()
        elif key == ord('q'): break

    cap.release(); cv2.destroyAllWindows()

# =============================================================
# 🚀 MAIN EXECUTION
# =============================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", type=int, choices=[1,2,3,4,5], help="Mode 1-5")
    args = parser.parse_args()
    m = args.mode

    if m is None:
        print("\nChoose a mode:\n1 Volume  2 Mouse  3 Game  4 Custom  5 Alphabet Writer")
        try:
            m = int(input("Enter number (1-5): ").strip())
        except:
            print("No selection. Exiting.")
            sys.exit(0)

    if m == 1: volume_mode()
    elif m == 2: mouse_mode()
    elif m == 3: game_mode()
    elif m == 4: custom_mode()
    elif m == 5: alphabet_writer()
    else: print("Invalid mode")

    print("✅ Program ended safely.")
