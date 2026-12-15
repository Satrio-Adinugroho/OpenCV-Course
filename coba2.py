import cv2


def main():
    # Memuat model pre-trained Haar Cascade untuk deteksi wajah
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        raise RuntimeError("Gagal memuat haarcascade_frontalface_default.xml")

    # Membuka kamera utama (0 = webcam bawaan)
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Tidak dapat mengakses kamera")

    # Menyimpan riwayat titik tengah wajah untuk jalur tracking
    trajectory = []
    max_trail = 25

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Gagal membaca frame dari kamera.")
                break

            # Mirror frame agar terasa alami seperti bercermin
            frame = cv2.flip(frame, 1)

            # Konversi ke grayscale untuk mempercepat deteksi
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.equalizeHist(gray)

            # Deteksi wajah
            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(80, 80),
            )

            if len(faces) > 0:
                # Pilih wajah terbesar sebagai target utama tracking
                x, y, w, h = max(faces, key=lambda box: box[2] * box[3])

                # Hitung titik tengah wajah
                cx = x + w // 2
                cy = y + h // 2
                trajectory.append((cx, cy))
                if len(trajectory) > max_trail:
                    trajectory.pop(0)

                # Gambar kotak deteksi dan titik pusat
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)
                cv2.putText(
                    frame,
                    f"Target ({cx}, {cy})",
                    (x, max(y - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2,
                )

                # Gambar jejak pergerakan wajah
                for i in range(1, len(trajectory)):
                    thickness = max(1, int((i / len(trajectory)) * 4))
                    cv2.line(
                        frame,
                        trajectory[i - 1],
                        trajectory[i],
                        (255, 200, 0),
                        thickness,
                    )
            else:
                # Hapus jejak perlahan jika wajah tidak terdeteksi
                if trajectory:
                    trajectory.pop(0)
                cv2.putText(
                    frame,
                    "Wajah tidak terdeteksi",
                    (20, 35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 165, 255),
                    2,
                )

            cv2.imshow("OpenCV Face Detection & Tracking", frame)

            # Tekan 'q' untuk keluar
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()