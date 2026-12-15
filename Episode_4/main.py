import cv2
import numpy as np

# CARA MEMBUAT BLANK, BLACK & WHITE, COLOUR IMAGES
# LALU KITA BELAJAR MEMBUAT BEBERAPA BENTUK SEPERTI GARIS, PERSEGI PANJANG, LINGKARAN, DLL

# membuat gambar matrix kosong
image = np.zeros((512, 512, 3), np.uint8)
print(image)
#image[20] = 255, 0, 0 # MEMBERIKAN COLOUR PENUH DI IMAGE

cv2.line(image, (0, 0), (image.shape[1], image.shape[0]), (0,255,0), 2) # MEMBERIKAN GARIS, WARNA GARIS, DAN THICKNESS NYA
cv2.rectangle(image, (350,100), (450,200), (0,0,255), cv2.FILLED) # MEMBUAT SEGITIGA DI DALAM WINDOW IMAGE
cv2.circle(image, (150,400), 50, (255,0,0), cv2.FILLED) # MEMBUAT LINGKARAN DI DALAM WINDOW IMAGE
cv2.putText(image, "Draw Shapes", (75,50),cv2.FONT_HERSHEY_COMPLEX,1,(0,150,0),2)

image = cv2.imshow("image", image)
cv2.waitKey(0)