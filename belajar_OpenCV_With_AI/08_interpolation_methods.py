import cv2

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

if image is None:
    print("Gambar tidak ditemukan")
    exit()

# memperbesar gambar menggunakan metode berbeda
nearest = cv2.resize(
    image, (1024, 1024),
    interpolation = cv2.INTER_AREA
)

linear = cv2.resize(
    image, (1024, 1024),
    interpolation = cv2.INTER_LINEAR
)

cubic = cv2.resize(
    image, (1024, 1024),
    interpolation = cv2.INTER_CUBIC
)

# menampilkan hasil
cv2.imshow("Nearest", nearest)
cv2.imshow("Linear", linear)
cv2.imshow("Cubic", cubic)

cv2.waitKey(0)
cv2.destroyAllWindows()
