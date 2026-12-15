# 02 – Image Properties

## 1. Tujuan Pembelajaran

Setelah mempelajari materi ini, diharapkan dapat:
- Memahami karakteristik dasar sebuah citra digital.
- Mengetahui struktur gambar yang direpresentasikan dalam bentuk array NumPy.
- Memahami fungsi atribut `shape`, `size`, `dtype`, dan `ndim`.
- Mengetahui cara memperoleh informasi mengenai ukuran dan dimensi gambar menggunakan OpenCV.

## 2. Dasar Teori

Dalam OpenCV, gambar direpresentasikan sebagai sebuah array NumPy. Setiap elemen pada array tersebut menyimpan nilai piksel yang membentuk gambar. Pada gambar berwarna, setiap piksel umumnya memiliki tiga nilai warna, yaitu Blue, Green, dan Red (BGR).

Untuk mengetahui karakteristik suatu gambar, NumPy menyediakan beberapa atribut yang dapat digunakan, seperti `shape`, `size`, `dtype`, dan `ndim`. Atribut-atribut tersebut membantu kita memahami ukuran gambar, jumlah elemen, tipe data, serta jumlah dimensi array.

## 3. Fungsi dan Atribut yang Digunakan

Beberapa atribut yang digunakan dalam materi ini adalah:

| Atribut | Fungsi |
|---|---|
| `image.shape` | Menampilkan ukuran array gambar dalam urutan tinggi, lebar, dan jumlah channel. |
| `image.size` | Menampilkan jumlah seluruh elemen dalam array gambar, termasuk nilai setiap channel. |
| `image.dtype` | Menampilkan tipe data yang digunakan untuk menyimpan nilai piksel. |
| `image.ndim` | Menampilkan jumlah dimensi array gambar. |

Pada gambar berwarna berukuran 512 × 512 piksel dengan tiga channel, nilai atributnya secara umum adalah:
- `shape`: `(512, 512, 3)`
- `size`: `786432`
- `dtype`: `uint8`
- `ndim`: `3`

Tipe data `uint8` merupakan bilangan integer tanpa tanda dengan ukuran 8 bit, sehingga dapat menyimpan nilai dari 0 hingga 255.

## 4. Implementasi Program

Berikut merupakan program untuk membaca gambar dan menampilkan informasi propertinya:

```python
import cv2

# Read the image
image = cv2.imread("../Resources/lenna_2.png")

# Check image properties
print("Image Shape: ", image.shape)
print("Image Size: ", image.size)
print("Image Dtype: ", image.dtype)
print("Image Ndim: ", image.ndim)
```

## 5. Eksperimen dan Hasil

Pada materi ini dilakukan beberapa percobaan untuk memahami perbedaan karakteristik gambar berdasarkan atribut yang tersedia.

### Eksperimen 1 – Mengubah Gambar Menjadi Grayscale

Gambar berwarna diubah menjadi grayscale menggunakan fungsi `cv2.cvtColor()` dengan kode konversi `cv2.COLOR_BGR2GRAY`.

```python
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

print("Grayscale Shape: ", gray_image.shape)
print("Grayscale Size: ", gray_image.size)
print("Grayscale Dtype: ", gray_image.dtype)
print("Grayscale Ndim: ", gray_image.ndim)
```

Pada gambar grayscale, jumlah channel berubah dari tiga menjadi satu. Oleh karena itu, array gambar hanya memiliki dua dimensi, yaitu tinggi dan lebar. Jika gambar berukuran 512 × 512 piksel, hasilnya adalah:
- `shape`: `(512, 512)`
- `size`: `262144`
- `dtype`: `uint8`
- `ndim`: `2`

### Eksperimen 2 – Menghitung Jumlah Piksel

Jumlah piksel pada gambar dapat diketahui dengan mengalikan tinggi dan lebar gambar.

```python
height, width = image.shape[:2]

total_pixels = height * width

print("Image Height: ", height)
print("Image Width: ", width)
print("Total Pixels: ", total_pixels)
```

Percobaan ini menunjukkan bahwa jumlah piksel berbeda dengan nilai `image.size` pada gambar berwarna. Hal tersebut karena `image.size` juga menghitung seluruh elemen dari ketiga channel warna.

### Eksperimen 3 – Mengubah Ukuran Gambar

Ukuran gambar diubah menggunakan fungsi `cv2.resize()` untuk melihat pengaruh perubahan dimensi terhadap properti gambar.

```python
resized_image = cv2.resize(image, (256, 256))

print("Resized Shape: ", resized_image.shape)
print("Resized Size: ", resized_image.size)
print("Resized Dtype: ", resized_image.dtype)
print("Resized Ndim: ", resized_image.ndim)
```

Setelah gambar diubah menjadi ukuran 256 × 256 piksel, nilai `shape` dan `size` akan berubah, sedangkan tipe data dan jumlah dimensinya tetap sama.

## 6. Analisis

Berdasarkan percobaan yang dilakukan, dapat diketahui bahwa setiap atribut memiliki fungsi yang berbeda dalam menjelaskan karakteristik gambar. Atribut `shape` digunakan untuk mengetahui tinggi, lebar, dan jumlah channel gambar, sedangkan `size` menunjukkan jumlah seluruh elemen yang tersimpan dalam array.

Pada gambar berwarna, jumlah elemen array lebih besar karena setiap piksel memiliki tiga channel warna. Ketika gambar diubah menjadi grayscale, jumlah channel berkurang sehingga jumlah elemen array juga menjadi lebih sedikit.

Selain itu, perubahan ukuran gambar menggunakan `cv2.resize()` memengaruhi nilai `shape` dan `size`, tetapi tidak selalu mengubah tipe data maupun jumlah dimensinya. Dengan memahami atribut-atribut tersebut, informasi dasar sebuah gambar dapat diketahui sebelum dilakukan pemrosesan lebih lanjut.

## 7. Kesimpulan

Melalui materi ini, dapat dipahami bahwa gambar pada OpenCV direpresentasikan dalam bentuk array NumPy. Atribut `shape`, `size`, `dtype`, dan `ndim` dapat digunakan untuk mengetahui karakteristik gambar, seperti ukuran, jumlah elemen, tipe data, dan jumlah dimensinya. Pemahaman ini menjadi dasar penting sebelum mempelajari proses pengolahan citra yang lebih lanjut.