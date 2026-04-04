# Sistem Penilaian Kepuasan Pelayanan Masyarakat (Fuzzy Logic)

Program ini adalah sistem pakar berbasis **Fuzzy Logic** (Logika Fuzzy) yang dirancang untuk menentukan tingkat kepuasan pelayanan masyarakat secara objektif berdasarkan empat kriteria utama. Program ini menggunakan library `scikit-fuzzy` untuk pemrosesan logika dan `pandas` untuk manajemen basis aturan.

## 📋 Fitur Utama
* **Otomatisasi Aturan**: Memuat 81 aturan fuzzy secara dinamis dari file Excel (`.xlsx`).
* **Multi-Kriteria**: Mengevaluasi Informasi, Persyaratan, Petugas, dan Sarana Prasarana.
* **Visualisasi Interaktif**: Menghasilkan grafik fungsi keanggotaan dan hasil inferensi menggunakan `matplotlib`.
* **Robust**: Menangani data input menggunakan library data science standar industri.

---

## 🛠️ Persiapan Lingkungan (Setup)

Pastikan Python sudah terinstal, lalu pasang pustaka yang diperlukan dengan menjalankan perintah berikut di terminal:

```bash
pip install numpy scikit-fuzzy matplotlib pandas openpyxl scipy
```

## 📐 Arsitektur Fuzzy
Sistem ini menggunakan empat variabel input (Informasi, Persyaratan, Petugas, Sarana Prasarana) dan satu variabel output (Kepuasan). Setiap variabel memiliki fungsi keanggotaan yang didefinisikan untuk kategori rendah, sedang, dan tinggi.
1. **Variabel Input** (Antecedent)
   Setiap variabel input memiliki rentang nilai 0 - 100 dengan klasifikasi:
   - **Tidak Memuaskan**: Domain rendah, direpresentasikan dengan kurva Trapesium.
   - **Cukup Memuaskan**: Domain sedang, direpresentasikan dengan kurva Segitiga.
   - **Sangat Memuaskan**: Domain tinggi, direpresentasikan dengan kurva Trapesium.

2. **Variabel Output** (Consequent)
   Variabel Kepuasan Pelayanan memiliki skala **0 - 400** yang terbagi menjadi 5 tingkat:
   - **Tidak Memuaskan**
   - **Kurang Memuaskan**
   - **Cukup Memuaskan**
   - **Memuaskan**
   - **Sangat Memuaskan**

3. **Basis Aturan** (Knowledge Base)
   Aturan logika disusun dalam format IF-THEN. Program membaca file 81_fuzzy_rules.xlsx yang harus memiliki header kolom sebagai berikut:
   - Kejelasan Informasi
   - Kejelasan Persyaratan
   - Kemampuan Petugas
   - Ketersediaan Sarpras
   - Kepuasan Pelayanan

---

## 🚀 Cara Penggunaan
1. **Siapkan File**: Pastikan PelayananMasyarakat.py dan 81_fuzzy_rules.xlsx berada dalam satu direktori yang sama.
2. **Jalankan Program**: Eksekusi file PelayananMasyarakat.py untuk memulai sistem pakar.
3. **Analisis Hasil:**
   - Program akan menampilkan jumlah aturan yang berhasil dimuat.
   - Nilai numerik hasil defuzzifikasi akan muncul di konsol.
   - Grafik fungsi keanggotaan akan muncul secara otomatis.

## Penjelasan Logika Kode
- **fuzz.trapmf & fuzz.trimf**: Digunakan untuk membangun bentuk kurva keanggotaan (membership function).
- **pd.read_excel**: Mengambil data dari Excel ke dalam DataFrame untuk iterasi pembuatan aturan (ctrl.Rule).
- **ctrl.ControlSystem**: Menghimpun seluruh aturan menjadi satu kesatuan mesin kecerdasan buatan.
- **Centroid Method**: Metode defuzzifikasi default yang digunakan untuk mengubah nilai fuzzy kembali menjadi nilai numerik (crisp).

---

## 📁 Struktur Proyek
```
Tugas2/
├── venv/                     # Lingkungan virtual Python
├── PelayananMasyarakat.py     # Script utama sistem pakar
├── 81_fuzzy_rules.xlsx         # File Excel berisi aturan fuzzy
└── README.md                  # Dokumentasi proyek
```