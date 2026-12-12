
# K03 LAB-KIT – Sistem Cerdas untuk Perencanaan Persiapan Praktikum

## 1. Identitas Proyek

- **Nama Proyek:** LAB-KIT (Laboratory Preparation Planning Agent)
- **Kelompok:** 4
- **Kasus:** K03 – LAB-KIT
- **Mata Kuliah:** Sistem Cerdas
- **Anggota Kelompok:**
  1. Dara – Programmer / Coding
  2. Widya – Dokumentasi / Laporan
  3. Putra – Testing / Pengujian

## 2. Deskripsi Proyek

LAB-KIT merupakan mini project sistem cerdas yang dirancang untuk membantu merencanakan persiapan praktikum laboratorium berdasarkan kondisi fasilitas dan ketersediaan perlengkapan.

Sistem memeriksa kondisi ruangan, listrik, jaringan, display utama, display cadangan, dan ketersediaan kit praktikum. Berdasarkan kondisi tersebut, sistem menentukan urutan tindakan yang dapat dilakukan sampai seluruh persyaratan persiapan praktikum terpenuhi.

Jika terjadi gangguan pada fasilitas, sistem dapat melakukan perencanaan ulang (replanning) berdasarkan kondisi terbaru.

## 3. Tujuan Proyek

1. Membuat agen cerdas untuk membantu perencanaan persiapan praktikum.
2. Menerapkan konsep state, action, dan precondition.
3. Mengimplementasikan Add Effect dan Delete Effect.
4. Menggunakan metode STRIPS Planning dan Uniform-Cost Search (UCS).
5. Menentukan urutan tindakan berdasarkan biaya paling rendah.
6. Menguji kemampuan sistem dalam menangani perubahan kondisi dan gangguan.

## 4. Metode yang Digunakan

### A. STRIPS Planning

STRIPS digunakan untuk menggambarkan tindakan berdasarkan tiga komponen:

- **Precondition:** Syarat yang harus terpenuhi sebelum tindakan dilakukan.
- **Add Effect:** Kondisi baru yang ditambahkan setelah tindakan dilakukan.
- **Delete Effect:** Kondisi lama yang dihapus setelah tindakan dilakukan.

### B. Uniform-Cost Search (UCS)

UCS merupakan metode pencarian yang digunakan untuk menemukan urutan tindakan dengan total biaya paling rendah. Setiap tindakan memiliki biaya yang berbeda dan sistem akan mencari rencana yang memenuhi seluruh persyaratan.

## 5. Gambaran Cara Kerja Sistem

1. Pengguna memasukkan kondisi fasilitas laboratorium.
2. Sistem memeriksa dan memvalidasi input.
3. Sistem menentukan state awal.
4. Sistem memeriksa precondition setiap action.
5. Sistem menjalankan pencarian menggunakan UCS.
6. Sistem menghasilkan urutan tindakan dan total biaya.
7. Sistem menampilkan status akhir.
8. Jika terjadi gangguan, sistem melakukan replanning berdasarkan kondisi terbaru.

## 6. Daftar Action

| No. | Action | Biaya |
|---|---|---:|
| 1 | OPEN_ROOM | 1 |
| 2 | POWER_ON | 1 |
| 3 | NET_ON | 1 |
| 4 | CONNECT_PRIMARY | 1 |
| 5 | CONNECT_BACKUP | 2 |
| 6 | PREPARE_KIT | 1 |
| 7 | DECLARE_READY | 1 |

## 7. Dataset dan Skenario

Proyek menggunakan enam skenario simulasi:

| ID | Skenario | Expected Output |
|---|---|---|
| L1 | Semua fasilitas tersedia | PLAN_FOUND |
| L2 | Display utama rusak, display cadangan tersedia | PLAN_FOUND |
| L3 | Display utama dan cadangan tidak tersedia | NO_PLAN |
| L4 | Tidak memiliki otorisasi | NO_PLAN |
| L5 | Jaringan tidak tersedia | NO_PLAN |
| L6 | Kit praktikum tidak tersedia | NO_PLAN |

Hasil aktual setiap skenario akan dibandingkan dengan expected output untuk mengetahui kesesuaian program.

## 8. Struktur Folder Proyek

```text
K03_LAB_KIT/
│
├── main.py
│
├── labkit/
│   ├── validation.py
│   ├── actions.py
│   ├── planner.py
│   └── explanation.py
│
├── data/
│   ├── dataset.json
│   └── dataset.csv
│
├── tests/
│   └── test_labkit.py
│
├── README.md
├── SYSTEM_CARD.md
├── REVISION_LOG.md
└── AI_LOG.md
```

Catatan: Struktur folder akan disesuaikan dengan implementasi akhir program.

## 9. Pembagian Tugas Anggota Kelompok

### A. Dara – Programmer / Coding

Bertanggung jawab dalam pengembangan program, meliputi:

1. Membuat struktur folder dan file Python.
2. Membuat validasi input.
3. Membuat state awal dan state tujuan.
4. Membuat daftar action dan precondition.
5. Mengimplementasikan Add Effect dan Delete Effect.
6. Membuat algoritma Forward UCS.
7. Membuat fitur replanning.
8. Mengintegrasikan seluruh kode program.
9. Memperbaiki kesalahan program berdasarkan hasil pengujian.

**Hasil pekerjaan:** Source code Python dan program yang dapat dijalankan.

### B. Widya – Dokumentasi / Laporan

Bertanggung jawab dalam penyusunan dokumentasi proyek, meliputi:

1. Menyusun laporan proyek P15.
2. Menjelaskan metode STRIPS dan UCS.
3. Mendokumentasikan state, action, dan aturan sistem.
4. Membuat README.md.
5. Membuat System Card.
6. Menyusun Risk Register.
7. Mengumpulkan screenshot implementasi dan pengujian.
8. Menyusun log penggunaan AI dan kontribusi anggota.
9. Menyusun dokumentasi akhir proyek.

**Hasil pekerjaan:** Laporan PDF, README.md, System Card, dan Risk Register.

### C. Putra – Testing / Pengujian

Bertanggung jawab dalam pengujian program, meliputi:

1. Menyusun skenario pengujian.
2. Menentukan expected output.
3. Menguji skenario L1 sampai L6.
4. Menguji input normal dan boundary.
5. Menguji input invalid dan missing.
6. Menguji konflik aturan dan prioritas.
7. Menguji gangguan dan replanning.
8. Membandingkan expected dan actual output.
9. Mencatat hasil PASS/FAIL.
10. Melaporkan kesalahan program kepada programmer.

**Hasil pekerjaan:** Tabel pengujian, bukti hasil pengujian, analisis pengujian, dan screenshot.

### Kerja Sama Kelompok

Walaupun setiap anggota memiliki tanggung jawab masing-masing, seluruh anggota tetap bekerja sama dalam memeriksa hasil, memahami mekanisme sistem, dan mempersiapkan presentasi serta UAS.

## 10. Pengujian Sistem

Pengujian dilakukan untuk memastikan program berjalan sesuai rancangan.

Kategori pengujian meliputi:

1. Normal test.
2. Boundary test.
3. Invalid input test.
4. Missing/unknown input test.
5. Konflik dan prioritas aturan.
6. Gangguan dan replanning.

Setiap pengujian mencatat:

- ID pengujian.
- Input.
- Expected output.
- Actual output.
- Status PASS/FAIL.
- Penjelasan hasil.

## 11. Risiko dan Keterbatasan

Beberapa risiko dan keterbatasan proyek:

1. Sistem menggunakan data simulasi, bukan sensor laboratorium nyata.
2. Sistem tidak mengendalikan perangkat fisik secara langsung.
3. Kesalahan input dapat memengaruhi hasil perencanaan.
4. Sistem hanya memberikan rekomendasi berdasarkan aturan yang telah dibuat.
5. Keputusan akhir dan tindakan fisik tetap memerlukan pengawasan petugas laboratorium.

## 12. Cara Menjalankan Program

Pastikan Python sudah terpasang pada komputer.

1. Clone repository GitHub.
2. Buka folder proyek melalui VS Code.
3. Buka terminal pada folder proyek.
4. Pastikan seluruh file program sudah tersedia.
5. Jalankan perintah:

```bash
python main.py
```

Jika program membutuhkan library tambahan, instal terlebih dahulu sesuai kebutuhan implementasi.

## 13. Kesimpulan

LAB-KIT merupakan penerapan sistem cerdas berbasis perencanaan tindakan untuk membantu persiapan praktikum laboratorium.

Dengan menggunakan STRIPS Planning dan Uniform-Cost Search, sistem dapat menentukan urutan tindakan berdasarkan kondisi fasilitas dan biaya yang tersedia.

Melalui pengujian dan replanning, sistem diharapkan mampu memberikan hasil perencanaan yang dapat dijelaskan, diuji, dan tetap memperhatikan batas penggunaan serta pengawasan manusia.

---

**Proyek Mini Project Sistem Cerdas – K03 LAB-KIT**  
**Kelompok 4**  
**Universitas Sanata Dharma**
