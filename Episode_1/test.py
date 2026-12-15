import cv2
import numpy as np

frameWidth = 640
frameHeight = 480

# program untuk membaca video
#cap = cv2.VideoCapture("Resources/testVideo.mp4")

#program untuk membaca video dari camera
cap = cv2.VideoCapture(0)
cap.set(3, frameWidth)
cap.set(4, frameHeight)

# program untuk melakukan perulangan terus menerus
while True:
    success, img = cap.read()
    cv2.imshow("Camera", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

#img = cv2.imread("Resources/Lenna.png")

#cv2.imshow("Lenna", img)
#cv2.waitKey(0)

