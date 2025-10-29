import cv2,cvzone,mediapipe as mp,numpy as np,tensorflow as tf
from cvzone.HandTrackingModule import HandDetector
from collections import deque,Counter
import time

model=tf.keras.models.load_model("alphabet_model.h5")
detector=HandDetector(maxHands=1,detectionCon=0.8)
cap=cv2.VideoCapture(0)
letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
buffer=deque(maxlen=10)
sentence=""
last_added=None
cooldown=0.5  # seconds to wait before adding same letter
last_time=time.time()

while True:
    ret,img=cap.read()
    if not ret: break
    hands,img=detector.findHands(img,flipType=False)
    if hands:
        x,y,w,h=hands[0]['bbox']
        offset=20
        imgCrop=img[y-offset:y+h+offset,x-offset:x+w+offset]
        if imgCrop.size==0: continue
        imgGray=cv2.cvtColor(imgCrop,cv2.COLOR_BGR2GRAY)
        imgGray=cv2.bitwise_not(imgGray)
        imgRes=cv2.resize(imgGray,(28,28))
        imgRes=imgRes/255.0
        imgRes=imgRes.reshape(1,28,28,1)
        pred=np.argmax(model.predict(imgRes),axis=1)[0]
        buffer.append(pred)
        most_common=Counter(buffer).most_common(1)[0][0]

        # Add to sentence if stable and cooldown passed
        if most_common!=last_added and time.time()-last_time>cooldown:
            sentence+=letters[most_common]
            last_added=most_common
            last_time=time.time()

        cv2.putText(img,letters[most_common],(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,2,(0,255,0),3)
        cv2.rectangle(img,(x-offset,y-offset),(x+w+offset,y+h+offset),(255,0,0),2)

    # Display the sentence on top
    cv2.putText(img,sentence,(10,50),cv2.FONT_HERSHEY_SIMPLEX,1.5,(0,0,255),3)
    cv2.imshow("EMNIST Hand Tracking - Sentence",img)
    if cv2.waitKey(1)&0xFF==27: break

cap.release()
cv2.destroyAllWindows()
