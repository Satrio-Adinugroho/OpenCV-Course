import cv2

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

# memeriksa gambar
if image is None:
    print("Gambar tidak ditemukan")
    exit()

# mengubah gambar menjadi grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

threshold_value = 127
max_value = 255

# melakukan binary threshold
ret, binary = cv2.threshold(
    gray,
    75,
    255,
    cv2.THRESH_BINARY
)

# eksperimen perubahan threshold
ret1, th_50 = cv2.threshold(
    gray, 50, 255, cv2.THRESH_BINARY
)

ret2, th_100 = cv2.threshold(
    gray, 100, 255, cv2.THRESH_BINARY
)

ret3, th_127 = cv2.threshold(
    gray, 127, 255, cv2.THRESH_BINARY
)

ret4, th_180 = cv2.threshold(
    gray, 180, 255, cv2.THRESH_BINARY
)

ret5 , th_220 = cv2.threshold(
    gray, 220, 255, cv2.THRESH_BINARY
)

# menggunakan jenis jenis thresholding
_, binary_inv = cv2.threshold(
    gray, 200, max_value, cv2.THRESH_BINARY_INV
)

_, trunc = cv2.threshold(
    gray, 150, max_value, cv2.THRESH_TRUNC
)

_, tozero = cv2.threshold(
    gray, 100, max_value, cv2.THRESH_TOZERO
)

_, tozero_inv = cv2.threshold(
    gray, 180, max_value, cv2.THRESH_TOZERO_INV
)

# menampilkan gambar
#cv2.imshow("Original image", image)
#cv2.imshow("Grayscale image", gray)
#cv2.imshow("Binary image", binary)
#cv2.imshow("Threshold 50", th_50)
#cv2.imshow("Threshold 100", th_100)
#cv2.imshow("Threshold 127", th_127)
#cv2.imshow("Threshold 180", th_180)
#cv2.imshow("Threshold 220", th_220)
#cv2.imshow("Binary Inverse", binary_inv)
#cv2.imshow("Truncate", trunc)
#cv2.imshow("To Zero", tozero)
#cv2.imshow("To Zero Inverse", tozero_inv)
cv2.imshow("Eksperimen 1", binary)
cv2.imshow("Eksperimen 2", binary_inv)
cv2.imshow("Eksperimen 3", trunc)
cv2.imshow("Eksperimen 4", tozero)
cv2.imshow("Eksperimen 5", tozero_inv)

# menampilkan nilai threshold
print("Threshold value: ", ret)
print("Original shape: ", image.shape)
print("Grayscale shape: ", gray.shape)
print("Binary shape: ", binary.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()