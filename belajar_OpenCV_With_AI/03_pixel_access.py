import cv2

# membaca gambar
image = cv2.imread("../Resources/lenna_2.png")

# mengambil nilai pixel pada koordinat tertentu
pixel = image[100, 100, 0] # (row, column)

# menampilkan nilai pixel
print("Pixel value: ", pixel)

# menampilkan setiap channel
print("Blue: ", pixel[0])
print("Green: ", pixel[1])
print("Red: ", pixel[2])