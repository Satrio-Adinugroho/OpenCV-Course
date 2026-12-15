import cv2

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

if image is None:
    print("Gambar tidak ditemukan")
    exit()

# mengubah ukuran menggunakan faktor skala
small = cv2.resize(
    image, None,
    fx=0.5,
    fy=0.5
)

large = cv2.resize(
    image, None,
    fx=2,
    fy=2
)

eksperimen_4 = cv2.resize(
    image, None,
    fx=0.25,
    fy=0.75
)

# menampilkan gambar
cv2.imshow("Original", image)
cv2.imshow("Small", small)
cv2.imshow("Large", large)
cv2.imshow("eksperimen_4", eksperimen_4)

# menampilkan dimensi
print("Original: ", image.shape)
print("Small: ", small.shape)
print("Large: ", large.shape)
print("Eksperimen 4: ", eksperimen_4.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()