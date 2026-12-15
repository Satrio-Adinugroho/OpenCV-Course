import cv2
import numpy as np

image1 = cv2.imread("../Resources/lenna.png")
image2 = cv2.imread("../Resources/Lenna_2.png")
print(image1.shape)
print(image2.shape)

image1 = cv2.resize(image1, (0, 0), None, 0.5, 0.5)
image2 = cv2.resize(image2, (0, 0), None, 0.5, 0.5)

image1 = cv2.cvtColor(image1, cv2.COLOR_GRAY2BGR)
# Hapus baris cv2.COLOR_GRAY2BGR karena image1 sudah 3 channel (BGR)

hor = np.hstack((image1, image2))
ver = np.vstack((image1, image2))

cv2.imshow("Vertical", ver)
cv2.imshow("Horizontal", hor)

cv2.waitKey(0)
cv2.destroyAllWindows()