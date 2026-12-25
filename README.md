# Pencarian Rumah Berdasarkan ID Menggunakan Linear Search (Iteratif) dan Binary Search (Rekursif)

## Identitas Kelompok
- **Anggota 1:** Imanuel Putra Palembangan — `103022500061`
- **Anggota 2:** Fadil Fauzi Firmansyah — `103022530008`
- **Kelas:** SE-49-04
- **Dosen Pengampu:** OCH
- **Nomor Soal:** 53

## 1. Deskripsi Studi Kasus Permasalahan
Seorang agen properti digital mengelola katalog **21.613 data properti** dari *King County House Pricing Dataset*. Saat ada pertanyaan dari klien mengenai detail sebuah rumah (harga, tahun dibangun `yr_built`, jumlah kamar mandi `bathrooms`, jumlah kamar tidur, luas bangunan, dan kode pos), agen harus menemukan data properti secara cepat dan akurat berdasarkan `id` properti.

Aplikasi web lokal berbasis **Python + Streamlit** ini menyediakan fitur pencarian properti berdasarkan `id` dengan:
- Pilihan **ukuran input data (`n`)** yang bisa diatur langsung oleh pengguna.
- Pilihan mode algoritma **Linear Search (Iteratif)** atau **Binary Search (Rekursif)** lewat **Strategy Pattern** tanpa mengubah kode pemanggil.
- Informasi **jumlah langkah (perbandingan)**, **waktu eksekusi**, **tabel perbandingan *running time***, dan **grafik *running time***.

## 2. Deskripsi Dua Algoritma & Relevansinya
Kedua algoritma diimplementasikan secara manual (tanpa fungsi `search`/`sort` bawaan bahasa) di `src/algorithms.py` melalui kontrak `SearchStrategy` dan kelas konteks `PropertySearcher`:

1. **Linear Search (Iteratif) — `LinearSearch`**
   - Memeriksa elemen satu per satu dari indeks awal sampai akhir menggunakan perulangan `for` hingga `target_id` ditemukan atau data habis.
   - **Relevansi:** Cocok untuk data berukuran kecil atau belum terurut tanpa biaya prapemrosesan (*sorting*).

2. **Binary Search (Rekursif) — `BinarySearch`**
   - Memerlukan data yang sudah terurut berdasarkan `id` (diurutkan manual menggunakan **Merge Sort** `merge_sort` di `src/algorithms.py`). Setiap panggilan rekursif memeriksa indeks tengah `mid = (low + high) // 2`, lalu membuang separuh ruang pencarian kiri atau kanan.
   - **Relevansi:** Sangat efisien untuk pencarian berulang pada katalog properti besar (hingga 21.613 data) karena jumlah langkah tumbuh logaritmik ($\log_2 n$).

## 3. Cara Menjalankan Aplikasi Secara Local
1. Pastikan Python 3.10+ sudah terpasang.
2. Masuk ke folder proyek:
   ```bash
   cd Imanuel_SE-49-04_HouseSearch
   ```
3. Install library pendukung:
   ```bash
   py -m pip install -r requirements.txt
   ```
4. *(Opsional)* Jalankan ulang benchmark untuk memperbarui data dan grafik PNG:
   ```bash
   py src/benchmark.py
   ```
5. Jalankan aplikasi web Streamlit:
   ```bash
   py -m streamlit run src/app.py
   ```
6. Aplikasi otomatis terbuka di browser pada alamat `http://localhost:8501`.

## 4. Screenshot Aplikasi (5 Screenshot Wajib)
Simpan hasil tangkapan layar aplikasi di folder `screenshots/` sesuai nama file berikut:

### 4.1 Tampilan Utama Aplikasi
![Tampilan Utama Aplikasi](screenshots/app_main.png)
*Menampilkan judul aplikasi, sidebar pengaturan ukuran input (`n`) dan pilihan mode algoritma (Strategy Pattern), tombol contoh ID, serta area hasil pencarian.*

### 4.2 Hasil Pencarian Versi Iteratif (Linear Search)
![Hasil Pencarian Linear Search Iteratif](screenshots/result_iterative.png)
*Menampilkan hasil pencarian rumah menggunakan `LinearSearch` beserta jumlah perbandingan, waktu eksekusi dalam mikrodetik (µs), dan detail properti.*

### 4.3 Hasil Pencarian Versi Rekursif (Binary Search)
![Hasil Pencarian Binary Search Rekursif](screenshots/result_recursive.png)
*Menampilkan hasil pencarian rumah menggunakan `BinarySearch` pada data terurut (`merge_sort`), terlihat jumlah perbandingan jauh lebih sedikit dibanding Linear Search.*

### 4.4 Tabel Perbandingan Running Time
![Tabel Running Time](screenshots/benchmark_table.png)
*Menampilkan tabel perbandingan waktu eksekusi dan jumlah langkah pada berbagai ukuran data (`n = 100` s.d. `1000`) untuk skenario best, average, dan worst case.*

### 4.5 Grafik Perbandingan Running Time
![Grafik Perbandingan Running Time](screenshots/benchmark_chart.png)
*Grafik hasil pengujian empiris waktu eksekusi (µs) dan jumlah perbandingan untuk Linear Search (iteratif) vs Binary Search (rekursif) pada 6 ukuran data asli (`n = 100, 200, 400, 600, 800, 1000`).*

## 5. Skenario Pengujian & Data Hasil Benchmark
Pengujian dilakukan menggunakan `time.perf_counter_ns()` di `src/benchmark.py` (hanya mengukur blok eksekusi algoritma pencarian):
- **Best Case:**
  - *Linear Search:* `target_id` adalah elemen indeks ke-0 (1 perbandingan).
  - *Binary Search:* `target_id` adalah elemen tepat di tengah `mid = (n - 1) // 2` pada data terurut (1 perbandingan).
- **Average Case:** Rata-rata dari 30 `target_id` yang dipilih acak dari subset ukuran `n` (diulang 50 kali per target).
- **Worst Case:** `target_id = -1` (tidak ada dalam dataset), sehingga Linear Search memeriksa seluruh `n` elemen dan Binary Search menelusuri kedalaman maksimum $\lfloor \log_2 n \rfloor + 1$.

| Ukuran Data (`n`) | Merge Sort (ms) | Linear Best (µs) | Linear Avg (µs) | Linear Worst (µs) | Binary Best (µs) | Binary Avg (µs) | Binary Worst (µs) | Langkah Linear Worst | Langkah Binary Worst |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **100** | 0.1031 | 0.157 | 1.488 | 3.098 | 0.207 | 0.688 | 0.659 | 100 | 6 |
| **200** | 0.1835 | 0.113 | 3.453 | 7.377 | 0.207 | 0.846 | 0.872 | 200 | 7 |
| **400** | 0.4536 | 0.131 | 9.421 | 14.732 | 0.229 | 0.867 | 0.904 | 400 | 8 |
| **600** | 0.7171 | 0.132 | 12.320 | 19.940 | 0.198 | 0.980 | 1.007 | 600 | 9 |
| **800** | 0.8425 | 0.113 | 15.412 | 35.021 | 0.248 | 1.178 | 1.097 | 800 | 9 |
| **1000** | 1.1921 | 0.121 | 22.874 | 41.196 | 0.247 | 1.028 | 1.087 | 1000 | 9 |

*Catatan: Pengurutan awal seluruh 21.613 data properti dengan Merge Sort membutuhkan waktu rata-rata **41.6 ms** satu kali di awal.*

## 6. Tabel Kelas Kompleksitas Algoritma
| Algoritma | Best Case | Average Case | Worst Case | Kompleksitas Ruang | Prasyarat Data |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Linear Search (Iteratif)** | $O(1)$ | $O(n)$ | $O(n)$ | $O(1)$ | Tidak wajib terurut |
| **Binary Search (Rekursif)** | $O(1)$ | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ (*call stack*) | Wajib terurut (`merge_sort`: $O(n \log n)$) |

## 7. Analisis Perbandingan (Empiris vs Teori)
Hasil pengujian empiris **konsisten dengan teori kompleksitas asimtotik**:
- **Linear Search (Iteratif):** Pada *best case* ($O(1)$), waktunya sangat cepat dan konstan (`0.113–0.157 µs`), bahkan sedikit lebih cepat dari *best case* Binary Search (`0.198–0.248 µs`) karena tidak memiliki *overhead* pemanggilan fungsi rekursif. Namun pada *average* dan *worst case*, waktu dan langkahnya naik secara **linear** (`3.098 µs` / 100 langkah di `n = 100` menjadi `41.196 µs` / 1000 langkah di `n = 1000`).
- **Binary Search (Rekursif):** Pada *average* dan *worst case*, waktu eksekusi hampir datar dan tumbuh **logaritmik** (`0.659 µs` / 6 langkah di `n = 100` menjadi `1.087 µs` / 9 langkah di `n = 1000`). Pada *worst case* `n = 1000`, Binary Search tercatat **~38x lebih cepat** dibandingkan Linear Search.

## 8. Mini ADR (Architecture Decision Record)
- **Konteks:** Aplikasi katalog properti mengelola **21.613 baris data** yang dicari berulang kali berdasarkan `id`. Biaya *Merge Sort* awal untuk seluruh dataset adalah **~41.6 ms** (sekali di awal).
- **Kapan Linear Search cukup dipakai?**
  1. Ukuran data kecil (`n <= 100`) atau pencarian hanya dilakukan sekali (*one-off search*) pada data yang belum terurut.
  2. Data sangat sering berubah (*write-heavy* / sering *insert* acak) sementara pencarian jarang dilakukan, sehingga biaya *re-sorting* $O(n \log n)$ lebih mahal daripada pencarian linear.
- **Kapan Binary Search lebih unggul?**
  1. Katalog berukuran sedang hingga besar (`n >= 200` hingga puluhan ribu baris) dengan frekuensi pencarian tinggi (*read-heavy*).
  2. Biaya *sorting* satu kali (`41.6 ms`) cepat terbayar karena setiap pencarian berikutnya turun drastis menjadi ~`1 µs` dengan hanya ~`9–15` perbandingan.
- **Keputusan:** Gunakan **Binary Search (Rekursif)** sebagai strategi utama untuk pencarian pada katalog properti terurut, dan pertahankan **Linear Search (Iteratif)** lewat *Strategy Pattern* untuk data sementara yang kecil atau belum terurut.

## 9. Referensi
1. King County House Pricing Dataset — [Kaggle](https://www.kaggle.com/datasets/alyelbadry/house-pricing-dataset)
2. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press.
3. Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design Patterns: Elements of Reusable Object-Oriented Software* (Strategy Pattern). Addison-Wesley.
