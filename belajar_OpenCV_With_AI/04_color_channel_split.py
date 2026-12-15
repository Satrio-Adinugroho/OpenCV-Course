import cv2

# membaca gambar
image = cv2.imread("../Resources/lenna.png")

# memisahkan channel BGR
blue, green, red = cv2.split(image)

# menampilkan gambar asli
cv2.imshow("original image", image)

# menampilkan masing masing channel
cv2.imshow("blue channel", blue)
cv2.imshow("green channel", green)
cv2.imshow("red channel", red)

# menampilkan ukuran masing masing channel
print("Blue shape", blue.shape)
print("Green shape", green.shape)
print("Red shape", red.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()

