import cv2
import numpy as np

path = "../Resources/Roads.jpg"

image = cv2.imread(path)

# MELIHAT UKURAN GAMBAR
print(image.shape)

width, height = 1000, 1000
image_resize = cv2.resize(image, (width, height))
print(image_resize.shape)

image_cropped = image[150:339, 230:287] # memotong gambar
image_cropped_resize = cv2.resize(image_cropped, (image.shape[1], image.shape[0])) # mengubah ukurang menjadi seperti ukuran awal



cv2.imshow("Road 1", image)
cv2.imshow("Road Resize", image_resize)
cv2.imshow("Road Cropped", image_cropped)
cv2.imshow("Road Cropped Resized", image_cropped_resize)
cv2.waitKey(0)