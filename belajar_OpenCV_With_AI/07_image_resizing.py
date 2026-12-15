import cv2

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

# Memeriksa apakah gambar berhasil di baca
if image is None:
    print("Gambar tidak ditemukan!")
    exit()

# Resize gambar
resized_1 = cv2.resize(image, (512, 256))
resized_2 = cv2.resize(image, (256, 512))
resized_3 = cv2.resize(image, (800, 800))

# menampilkan gambar
cv2.imshow("Original 512x512", image)
cv2.imshow("Resize 256x256", resized_1)
cv2.imshow("Resized 128x128", resized_2)
cv2.imshow("Resized 1024x1024", resized_3)

# menampilkan ukuran gambar
print("Original: ", image.shape)
print("Resized 1: ", resized_1.shape)
print("Resized 2: ", resized_2.shape)
print("Resized 3: ", resized_3.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()
