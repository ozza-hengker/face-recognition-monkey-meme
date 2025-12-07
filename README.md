---

# 🐵 Face Recognition Monkey Meme Generator

Proyek **Computer Vision** seru yang memanfaatkan **Artificial Intelligence** untuk mendeteksi ekspresi wajah dan gestur tangan kamu, lalu menampilkan meme monyet yang sesuai secara real-time! Diciptakan menggunakan **Python**, **OpenCV**, dan **Google MediaPipe**.


---

## ✨ Fitur Utama

* **Real-time Detection**: Mendeteksi wajah dan tangan tanpa delay.
* **Dual Window**:

  * **Main Camera**: Menampilkan wajah kamu dengan tracking box hijau (bersih tanpa gangguan gambar).
  * **Reaction Window**: Menampilkan meme monyet di layar terpisah.
* **3 Pemicu Unik (Triggers)**:

  * 🤔 **Mode Mikir**: Tempelkan jari telunjuk ke mulut.
  * 😱 **Mode Kaget**: Buka mulut lebar-lebar (Mangap).
  * 💡 **Mode Ide**: Angkat tangan dan acungkan jari telunjuk ke atas.
* **Multi-Trigger**: Bisa menampilkan beberapa reaksi sekaligus jika kamu melakukan kombinasi gerakan!

---

## 🛠️ Teknologi yang Digunakan

* **OpenCV**: Untuk pemrosesan gambar dan akses kamera.
* **MediaPipe**: Untuk mendeteksi landmarks wajah (**FaceMesh**) dan tangan (**Hands**).
* **NumPy**: Untuk operasi matriks gambar.

---

## 🚀 Cara Install & Menjalankan

Ikuti langkah-langkah berikut untuk mencoba di komputer kamu:

### 1. Clone Repository

```bash
git clone https://github.com/ozza-hengker/face-recognition-monkey-meme.git
cd face-recognition-monkey-meme
```

### 2. Install Library

Pastikan kamu sudah menginstall **Python**, lalu jalankan perintah ini di terminal:

```bash
pip install opencv-python mediapipe numpy
```

### 3. Siapkan Gambar

Pastikan file gambar berikut ada di dalam folder project (file sudah disertakan dalam repo ini):

* `monyet_mikir.jpg`
* `monyet_kaget.jpg`
* `monyet_dapatide.jpg`

### 4. Jalankan Program

```bash
python main.py
```

(Ganti `main.py` dengan nama file python kamu jika berbeda)

---

## 🎮 Cara Main

1. Jalankan program, akan muncul dua jendela: **Main Camera** dan **Reaction Window**.
2. Pastikan wajah dan tanganmu terlihat di kamera.
3. Lakukan gerakan berikut untuk memunculkan meme:

| **Gerakan**               | **Reaksi**             | **Gambar**            |
| ------------------------- | ---------------------- | --------------------- |
| Telunjuk nyentuh bibir    | Monyet sedang berpikir | `monyet_mikir.jpg`    |
| Buka mulut lebar (Aaa!)   | Monyet kaget/syok      | `monyet_kaget.jpg`    |
| Acungkan telunjuk ke atas | Monyet dapat ide       | `monyet_dapatide.jpg` |

Tekan tombol **q** pada keyboard untuk keluar.

---

## 🤝 Kontribusi

Mau menambahin fitur baru? Atau menambah koleksi monyetnya? Silakan:

1. Fork repository ini.
2. Buat branch fitur baru (`git checkout -b fitur-keren`).
3. Commit perubahan kamu (`git commit -m 'Menambahkan fitur keren'`).
4. Push ke branch (`git push origin fitur-keren`).
5. Buat **Pull Request**.

---

## 👨‍💻 Author

* **Nama**: Ozza
* **GitHub**: [@ozza-hengker](https://github.com/ozza-hengker)

---

### Happy Coding! 🍌
