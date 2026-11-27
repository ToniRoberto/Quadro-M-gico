import cv2
from cvzone.HandTrackingModule import HandDetec
import mediapipe as mp

video = cv2.VideoCapture(0,cv2.CAP_DSHOW)

#video.set(propId:3, value:1280)
#video.set(propId:4, value:720)

#detector = HandDetector()

while True:
    check,img = video.read()
    #resultado = detector.findHands(img)

    cv2.imshow('Img',img)
    if cv2.waitKey(1)==27:
        break