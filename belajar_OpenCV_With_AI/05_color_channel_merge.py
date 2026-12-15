import cv2

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

# Memisahkan channel
blue, green, red = cv2.split(image)

# menggabungkan kembali channel
merged_image = cv2.merge([red, green, blue])

# menampilkan gambar
cv2.imshow("Original image", image)
cv2.imshow("Merged image", merged_image)

# memeriksa ukuran gambar
print("Original shape ", image.shape)
print("Merged shape: ", merged_image.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()
