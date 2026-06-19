import cv2
import numpy as np
import os
import time
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

from keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
import pygame
from threading import Thread

pygame.mixer.init()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def start_alarm():
    try:
        pygame.mixer.music.load(os.path.join(BASE_DIR, "data", "drowsiness_alert.mp3"))
        pygame.mixer.music.play()
    except Exception as e:
        print("Alarm error:", e)

face_cascade      = cv2.CascadeClassifier(os.path.join(BASE_DIR, "data", "haarcascade_frontalface_default.xml"))
left_eye_cascade  = cv2.CascadeClassifier(os.path.join(BASE_DIR, "data", "haarcascade_lefteye_2splits.xml"))
right_eye_cascade = cv2.CascadeClassifier(os.path.join(BASE_DIR, "data", "haarcascade_righteye_2splits.xml"))
model = load_model(os.path.join(BASE_DIR, "drowiness_detector.h5"))

print("Model and cascades loaded successfully!")
print("Press 'Q' to quit.")

# Try camera index 0, fallback to 1
cap = None
for idx in [0, 1]:
    cap = cv2.VideoCapture(idx, cv2.CAP_MSMF)
    time.sleep(1)  # Give camera time to initialise
    if cap.isOpened():
        ret, test_frame = cap.read()
        if ret and test_frame is not None:
            print(f"Camera opened on index {idx}")
            break
        cap.release()
        cap = None

if cap is None:
    print("ERROR: Could not open webcam on index 0 or 1.")
    exit()

count = 0
alarm_on = False
status1 = 3
status2 = 3

try:
    while True:
        ret, frame = cap.read()
        if not ret or frame is None:
            print("Failed to grab frame, retrying...")
            time.sleep(0.1)
            continue

        height = frame.shape[0]
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 1)
            roi_gray  = gray[y:y+h, x:x+w]
            roi_color = frame[y:y+h, x:x+w]

            left_eye  = left_eye_cascade.detectMultiScale(roi_gray)
            right_eye = right_eye_cascade.detectMultiScale(roi_gray)

            for (x1, y1, w1, h1) in left_eye:
                cv2.rectangle(roi_color, (x1, y1), (x1+w1, y1+h1), (0, 255, 0), 1)
                eye1 = roi_color[y1:y1+h1, x1:x1+w1]
                eye1 = cv2.resize(eye1, (145, 145))
                eye1 = eye1.astype('float') / 255.0
                eye1 = img_to_array(eye1)
                eye1 = np.expand_dims(eye1, axis=0)
                pred1 = model.predict(eye1, verbose=0)
                status1 = np.argmax(pred1)
                break

            for (x2, y2, w2, h2) in right_eye:
                cv2.rectangle(roi_color, (x2, y2), (x2+w2, y2+h2), (0, 255, 0), 1)
                eye2 = roi_color[y2:y2+h2, x2:x2+w2]
                eye2 = cv2.resize(eye2, (145, 145))
                eye2 = eye2.astype('float') / 255.0
                eye2 = img_to_array(eye2)
                eye2 = np.expand_dims(eye2, axis=0)
                pred2 = model.predict(eye2, verbose=0)
                status2 = np.argmax(pred2)
                break

            if status1 == 2 and status2 == 2:
                count += 1
                cv2.putText(frame, "Eyes Closed, Frame count: " + str(count),
                            (10, 30), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 1)
                if count >= 10:
                    cv2.putText(frame, "DROWSINESS DETECTED!!!",
                                (50, height - 20), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2)
                    if not alarm_on:
                        alarm_on = True
                        t = Thread(target=start_alarm)
                        t.daemon = True
                        t.start()
            else:
                cv2.putText(frame, "Eyes Open", (10, 30),
                            cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 1)
                count = 0
                alarm_on = False

        cv2.imshow("Drowsiness Detector", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    # Always release camera properly
    cap.release()
    cv2.destroyAllWindows()
    pygame.mixer.quit()
    time.sleep(1)  # Allow OS to fully release camera
    print("Camera released. Safe to restart.")