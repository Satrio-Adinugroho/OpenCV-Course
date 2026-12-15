import cv2

# membaca gambar
image = cv2.imread("../Resources/lenna_2.png")

# memeriksa properti gambar
print("Image Shape: ", image.shape) # ukuran image dalam pixel
print("Image Size: ", image.size) # jumlah elemen dalam array gambar (numerik)
print("Image Dtype: ", image.dtype) # tipe data yang digunakan untuk nilai pixel (Unsign Integer 8 bit)
print("Image Ndim: ", image.ndim) # jumlah dimensi array (tinggi, lebar, warna)
