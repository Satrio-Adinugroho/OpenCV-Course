import cv2

# membaca gambar
image = cv2.imread("../Resources/Lenna.png")

# memeriksa gambar
if image is None:
    print("Gambar tidak ditemukan")
    exit()

# menampilkan gambar original
#cv2.imshow("Original image", image)

# melakukan cropping
#cropeed = image[100:300, 100:300]

# eksperimen 1
eksperimen_1 = image[0:128, 0:128]

# eksperimen 2
eksperimen_2 = image[156:356, 156: 356]

# eksperimen 3
eksperimen_3 = image[362:512, 362:512]

# eksperimen 4
eksperimen_4 = image[0:150, 0:300]

# menampilkan hasil cropping
#cv2.imshow("Cropped image", cropeed)
cv2.imshow("Crop 1", eksperimen_1)
cv2.imshow("Crop 2", eksperimen_2)
cv2.imshow("Crop 3", eksperimen_3)
cv2.imshow("Crop 4", eksperimen_4)

# menampilkan ukuran gambar
#print("Original shape: ", image.shape)
#print("Cropped image: ", cropeed.shape)
print("Eksperimen 1: ", eksperimen_1.shape)
print("Eksperimen 2: ", eksperimen_2.shape)
print("Eksperimen 3: ", eksperimen_3.shape)
print("Eksperimen 4: ", eksperimen_4.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()