import cv2
import numpy as np

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

# memeriksa gambar
if image is None:
    print("Gambar tidak ditemukan")
    exit()

# menentukan sudut rotasi
angle = 45

# mendapatkan ukuran gambar
(h, w) = image.shape[:2]

# menentukan titik pusat rotasi
center = (w // 2, h // 2)

# membuat matrix rotasi
matrix = cv2.getRotationMatrix2D(center, angle, 1.0)

# menghitung ukuran canvas baru
cos = abs(matrix[0, 0])
sin = abs(matrix[0, 1])

new_w = int((h * sin) + (w * cos))
new_h = int((h * cos) + (w * sin))

# menyesuaikan posisi pusat rotasi
matrix[0, 2] += (new_w / 2) - center[0]
matrix[1, 2] += (new_h / 2) - center[1]

# menerapkan rotasi dengan kanvas baru
rotate_full = cv2.warpAffine(
    image,
    matrix,
    (new_w, new_h)
)

# menampilkan gambar original
cv2.imshow("Original Image", image)

# membuat matrix rotasi
#matrix_1 = cv2.getRotationMatrix2D(center, 45, 1.0)
#matrix_2 = cv2.getRotationMatrix2D(center, 90, 1.0)
#matrix_3 = cv2.getRotationMatrix2D(center, -45, 1.0)

# menerapkan rotasi
#rotate_1 = cv2.warpAffine(image, matrix_1, (w, h))
#rotate_2 = cv2.warpAffine(image, matrix_2, (w, h))
#rotate_3 = cv2.warpAffine(image, matrix_3, (w, h))

# menampilkan hasil rotasi
#cv2.imshow("Rotation 45 degree", rotate_1)
#cv2.imshow("Rotation 90 Degree", rotate_2)
#cv2.imshow("Rotation -45 Degree", rotate_3)
cv2.imshow("Rotation without cropping", rotate_full)

# menampilkan ukuran gambar
#("Original shape: ", image.shape)
#print("Rotation 45: ", rotate_1.shape)
#("Rotation 90: ", rotate_2.shape)
#print("Rotation -45: ", rotate_3.shape)
print("Rotated: ", rotate_full.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()

