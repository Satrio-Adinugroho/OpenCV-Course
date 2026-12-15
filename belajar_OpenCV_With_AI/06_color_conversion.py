import cv2

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

# konversi BGR ke Greyscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# konversi BGR ke RGB
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# konversi BGR ke HSV
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# menampilkan hasil
cv2.imshow("Original BGR", image)
cv2.imshow("Greyscale", gray_image)
cv2.imshow("RGB", rgb_image)
cv2.imshow("HSV", hsv_image)

# Memeriksa ukuran gambar
print("BGR Shape:", image.shape)
print("Gray Shape:", gray_image.shape)
print("RGB Shape:", rgb_image.shape)
print("HSV Shape:", hsv_image.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()
