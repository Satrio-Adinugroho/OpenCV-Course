# 01. Read and Display Images

## 1. Tujuan Pembelajaran

Setelah mempelajari materi ini, diharapkan mampu:

- Memahami cara membaca gambar menggunakan OpenCV.
- Menampilkan gambar melalui jendela aplikasi OpenCV.
- Memahami fungsi dasar untuk mengelola tampilan gambar.
- Mengetahui cara menutup jendela tampilan OpenCV dengan benar.

## 2. Dasar Teori

OpenCV (Open Source Computer Vision Library) merupakan library yang digunakan untuk pengolahan citra dan pengembangan aplikasi computer vision. Salah satu operasi paling dasar dalam pengolahan citra adalah membaca dan menampilkan gambar.

Pada Python, OpenCV menyediakan beberapa fungsi yang memungkinkan program mengakses file gambar, menampilkannya dalam sebuah jendela, serta mengatur interaksi sederhana dengan keyboard.

Dalam materi ini, proses pembelajaran dimulai dengan membaca sebuah gambar dari direktori penyimpanan menggunakan fungsi `cv2.imread()`. Gambar yang berhasil dibaca kemudian ditampilkan menggunakan `cv2.imshow()`.

Agar jendela gambar tidak langsung tertutup setelah program dijalankan, digunakan `cv2.waitKey(0)` untuk menunggu input keyboard. Setelah pengguna menekan tombol, fungsi `cv2.destroyAllWindows()` digunakan untuk menutup seluruh jendela yang dibuat oleh OpenCV.

## 3. Fungsi OpenCV yang Digunakan

### A. `cv2.imread()`

Digunakan untuk membaca gambar dari lokasi file dan menyimpannya ke dalam variabel sebagai array NumPy.

Sintaks:

```python
image = cv2.imread("path/to/image.png")
```

Parameter:
- `filename`: lokasi atau path gambar yang akan dibaca.

Fungsi ini menghasilkan array gambar apabila file berhasil dibaca. Jika file tidak ditemukan atau gagal dibaca, hasilnya adalah `None`.

### B. `cv2.imshow()`

Digunakan untuk menampilkan gambar dalam sebuah jendela.

Sintaks:

```python
cv2.imshow("Window Name", image)
```

Parameter:
- `winname`: nama jendela yang akan ditampilkan.
- `mat`: variabel yang berisi gambar.

### C. `cv2.waitKey()`

Digunakan untuk menunggu input keyboard selama waktu tertentu.

Sintaks:

```python
cv2.waitKey(delay)
```

Parameter:
- `delay`: waktu tunggu dalam milidetik. Nilai `0` berarti program menunggu hingga pengguna menekan tombol keyboard.

### D. `cv2.destroyAllWindows()`

Digunakan untuk menutup seluruh jendela tampilan yang dibuat menggunakan fungsi OpenCV.

Sintaks:

```python
cv2.destroyAllWindows()
```

## 4. Implementasi Program

Berikut implementasi dasar untuk membaca dan menampilkan gambar menggunakan OpenCV:

```python
import cv2

# Read image
image = cv2.imread("../Resources/lenna_2.png")

# Display image
cv2.imshow("My First OpenCV Image", image)

# Wait for keyboard input
cv2.waitKey(0)

# Close all OpenCV windows
cv2.destroyAllWindows()
```

## 5. Analisis Program

Berdasarkan implementasi tersebut, proses dimulai dengan mengimpor library OpenCV menggunakan `import cv2`. Selanjutnya, gambar dibaca dari direktori Resources menggunakan `cv2.imread()` dan disimpan ke dalam variabel `image`.

Setelah gambar berhasil dibaca, `cv2.imshow()` digunakan untuk menampilkan gambar dengan judul jendela "My First OpenCV Image". Fungsi `cv2.waitKey(0)` memastikan jendela tetap terbuka sampai pengguna menekan tombol keyboard.

Terakhir, `cv2.destroyAllWindows()` menutup seluruh jendela OpenCV sehingga program dapat berakhir dengan baik.

Perlu diperhatikan bahwa path gambar harus sesuai dengan lokasi file yang sebenarnya. Apabila gambar tidak ditemukan, fungsi `cv2.imread()` akan menghasilkan `None`, sehingga gambar tidak dapat ditampilkan sebagaimana mestinya.

## 6. Kesimpulan

Pada materi ini, telah dipelajari operasi dasar OpenCV untuk membaca dan menampilkan gambar. Fungsi `cv2.imread()` digunakan untuk membaca gambar, `cv2.imshow()` untuk menampilkannya, `cv2.waitKey()` untuk mengatur waktu tunggu input keyboard, dan `cv2.destroyAllWindows()` untuk menutup jendela tampilan.

Materi ini menjadi dasar sebelum mempelajari proses pengolahan citra yang lebih kompleks menggunakan OpenCV.