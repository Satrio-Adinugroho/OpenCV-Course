import cv2
import numpy as np

# Program untuk membaca image
img = cv2.imread("../Resources/Lenna.png")

# Perintah untuk menampilkan image
cv2.imshow("Lenna", img) # (nama window,

cv2.waitKey(0) # Perintah delay window berjalan ( 0 = terus menerus)
