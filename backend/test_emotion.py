from deepface import DeepFace
import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not opening")
    exit()

ret, frame = cap.read()

cap.release()

if not ret:
    print("Image capture failed")
    exit()

result = DeepFace.analyze(
    frame,
    actions=['emotion'],
    enforce_detection=False
)

print(result)