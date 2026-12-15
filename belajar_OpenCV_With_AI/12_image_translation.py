import cv2
import numpy as np

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

# memeriksa gambar
if image is None:
    print("Gambar tidak ditemukan")
    exit()

# mendapatkan ukuran gambar
(h, w) = image.shape[:2]

# menampilkan gambar original
cv2.imshow("Original image", image)

# eksperimen 1: geser ke kanan
M1 = np.float32([[1, 0, 100],
                 [0, 1, 0]])

# eksperimen 2: geser ke kiri
M2 = np.float32([[1, 0, -100],
                 [0, 1, 0]])

# eksperimen 3: geser ke bawah
M3 = np.float32([[1, 0, 0],
                 [0, 1, 100]])

# eksperimen 4: geser ke atas
M4 = np.float32([[1, 0, 0],
                 [0, 1, -100]])

# eksperimen 5
M5 = np.float32([[1, 0, 150],
                 [0, 1, 100]])

# eksperimen 6
M6 = np.float32([[1, 0, -150],
                 [0, 1, 100]])

# eksperimen 7
M7 = np.float32([[1, 0, 100],
                 [0, 1, -150]])

# eksperimen 8
M8 = np.float32([[1, 0, -100],
                 [0, 1, -150]])

# menerapkan translation
translate_1 = cv2.warpAffine(image, M1, (w, h))
translate_2 = cv2.warpAffine(image, M2, (w, h))
translate_3 = cv2.warpAffine(image, M3, (w, h))
translate_4 = cv2.warpAffine(image, M4, (w, h))
translate_5 = cv2.warpAffine(image, M5, (w, h))
translate_6 = cv2.warpAffine(image, M6, (w, h))
translate_7 = cv2.warpAffine(image, M7, (w, h))
translate_8 = cv2.warpAffine(image, M8, (w, h))

# menampilkan hasil
cv2.imshow("Translate Right", translate_1)
cv2.imshow("Translate Left", translate_2)
cv2.imshow("Translate Down", translate_3)
cv2.imshow("Translate Up", translate_4)
cv2.imshow("Eksperimen 5", translate_5)
cv2.imshow("Eksperimen 6", translate_6)
cv2.imshow("Eksperimen 7", translate_7)
cv2.imshow("Eksperimen 8", translate_8)

# menampilkan ukuran gambar
print("Original: ", image.shape)
print("Right: ", translate_1.shape)
print("Left: ", translate_2.shape)
print("Down: ", translate_3.shape)
print("Up: ", translate_4.shape)
print("Eskperimen 5: ", translate_5.shape)
print("Eskperimen 6: ", translate_6.shape)
print("Eskperimen 7: ", translate_7.shape)
print("Eskperimen 8: ", translate_8.shape)


cv2.waitKey(0)
cv2.destroyAllWindows()
