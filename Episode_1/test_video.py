import cv2

# mendefinisikan lebar dan tinggi bingkai
frameWidth = 840
frameHeight = 480


# program untuk membaca video
cap_video = cv2.VideoCapture("../Resources/testVideo.mp4")
# cap_video.set(4, frameWidth)
# cap_video.set(3, frameHeight)

# perintah perulangan membaca video
while True:
    sucess, image = cap_video.read() # membaca bingkai dari cap dan menyimpan ke dalam img
    image = cv2.resize(image, (frameWidth, frameHeight)) # mengubah ukuran window dengan fungsi resize
    cv2.imshow("Video", image)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
