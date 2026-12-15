import cv2

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

# memeriksa gambar
if image is None:
    print("Gambar tidak ditemuukan")
    exit()

# melakukan image flipping
flip_horizontal = cv2.flip(image, 1)
flip_vertical = cv2.flip(image, 0)
flip_both = cv2.flip(image, -1)
flip_orientasi_semula = cv2.flip(flip_horizontal, 1)

# menampilkan gambar
cv2.imshow("Original", image)
cv2.imshow("Horizontal Flip", flip_horizontal)
cv2.imshow("Vertical Flip", flip_vertical)
cv2.imshow("Horizontal and Vertical Flip", flip_both)
cv2.imshow("Orientasi semula", flip_orientasi_semula)

# menampilkan ukuran gambar
print("Original: ", image.shape)
print("Horizontal flip: ", flip_horizontal.shape)
print("Vertical flip: ", flip_vertical.shape)
print("Both flip: ", flip_both.shape)
print("Orientasi semula: ", flip_orientasi_semula.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()
