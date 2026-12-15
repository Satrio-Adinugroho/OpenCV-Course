import cv2

# membaca gambar
image = cv2.imread("../Resources/lenna_2.png")

# menampilkan gambar
cv2.imshow("My First OpenCV Image", image)

# menunggu tombol keyboard
cv2.waitKey(0)

# menutup semua jendela OpenCV
cv2.destroyAllWindows()