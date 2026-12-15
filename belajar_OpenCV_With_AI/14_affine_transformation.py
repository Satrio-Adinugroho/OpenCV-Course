import cv2
import numpy as np

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

# memeriksa gambar
if image is None:
    print("Gambar tidak ditemukan")
    exit()

# mengambil ukuran gambar
rows, cols = image.shape[:2]

# menentukan tiga titik koordinat awal
pts1 = np.float32([
    [50, 50],
    [200, 50],
    [50, 200]
])

# menentukan tiga titik koordinat tujuan
pts2 = np.float32([
    [100, 50],
    [300, 100],
    [150, 300]
])

# membuat matriks transofrmasi affine
M = cv2.getAffineTransform(pts1, pts2)

# menerapkan transformasi affine
affine = cv2.warpAffine(
    image,
    M,
    (cols, rows)
)

# menampilkan hasil
cv2.imshow("Original image", image)
cv2.imshow("Affine transformation", affine)

# menampilkan matriks transformasi
print("Matriks Affine: ")
print(M)

# menampilkan ukuran
print("Original: ", image.shape)
print("Affine: ", affine.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()