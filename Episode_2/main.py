import cv2
import numpy as np

kernel = np.ones((5 ,5), np.uint8)
print(kernel)

path = "../Resources/Lenna.png"

# BASIC FUNCTION FOR OPEN CV
image = cv2.imread(path) # MENYIMPAN PERINTAH MEMBACA IMAGE KE VARIABEL "image"
image_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) # MENGUBAH WARNA MENJADI ABU ABU
image_blur = cv2.GaussianBlur(image_gray, (7, 7), 0) # MENAMBAHKAN BLUR KE IMAGE
image_canny = cv2.Canny(image_blur, 100, 200) # MENGUBAH IMAGE MENJADI GARIS GARIS
image_dilation = cv2.dilate(image_canny, kernel, iterations = 1) # MENDILATASI IMAGE CANNY
image_erosion = cv2.erode(image_dilation, kernel, iterations = 1) # EROSI IMAGE DILATASI

# SHOW THE IMAGE
cv2.imshow("Lenna", image)
cv2.imshow("GrayScale", image_gray)
cv2.imshow("Blur", image_blur)
cv2.imshow("Canny", image_canny)
cv2.imshow("Dilation", image_dilation)
cv2.imshow("Erosion", image_erosion)
cv2.waitKey(0)