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

# menentukan empat titik koordinat awal
pts1 = np.float32([
    [50, 50],
    [450, 50],
    [50, 450],
    [450, 450]
])

# menentukan empat titik koordinat tujuan
pts2 = np.float32([
    [100, 150],
    [400, 150],
    [50, 450],
    [450, 450]
])

# menghitung matriks perspektif
M = cv2.getPerspectiveTransform(pts1, pts2)

# melakukan transformasi perspektif
perspective = cv2.warpPerspective(
    image, M, (cols, rows)
)

# menampilkan matriks
print("Matriks perspective: ")
print(M)

print("Original: ", image.shape)
print("Perspective: ", perspective.shape)

# menampilkan hasil
cv2.imshow("Original image", image)
cv2.imshow("Perspective Transformation", perspective)

cv2.waitKey(0)
cv2.destroyAllWindows()