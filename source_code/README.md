# Dashboard Analisis Penjualan dan Perilaku Pelanggan

## 1. Deskripsi Proyek

Proyek ini merupakan aplikasi dashboard interaktif berbasis Python menggunakan Streamlit untuk menganalisis kinerja penjualan dan perilaku pelanggan pada dua jenis bisnis, yaitu bisnis musik digital dan bisnis retail.

Aplikasi ini menggunakan dua database:
- **Chinook**: Database toko musik digital yang digunakan untuk menganalisis penjualan musik dan preferensi pelanggan.
- **Classicmodels**: Database perusahaan retail miniatur kendaraan yang digunakan untuk menganalisis kinerja penjualan dan produk.

Dashboard menyediakan KPI, visualisasi data, tabel analisis, insight, serta filter interaktif untuk membantu pengguna memahami informasi dari masing-masing database.

## 2. Teknologi yang Digunakan

- Python
- Streamlit
- Pandas
- SQLAlchemy
- MySQL/MariaDB
- PyMySQL
- Python-dotenv
- XAMPP dan phpMyAdmin

## 3. Struktur Folder

```text
Proyek_Dashboard/
│
├── database/
│   ├── chinook.sql
│   └── classicmodels.sql
│
├── dokumentasi/
│
└── source_code/
    ├── app.py
    ├── pages/
    │   ├── 1_Chinook.py
    │   └── 2_Classicmodels.py
    ├── queries/
    ├── requirements.txt
    ├── .env
    ├── .env.example
    └── README.md
```

## 4. Persyaratan Instalasi

Sebelum menjalankan aplikasi, pastikan perangkat telah memiliki:
1. Python.
2. Visual Studio Code.
3. XAMPP atau server MariaDB/MySQL.
4. Browser untuk mengakses aplikasi Streamlit.

## 5. Instalasi dan Konfigurasi

### A. Menyiapkan Source Code

1. Ekstrak file ZIP proyek.
2. Buka folder `Proyek_Dashboard` menggunakan Visual Studio Code.
3. Buka terminal pada Visual Studio Code.
4. Masuk ke folder `source_code`:

```bash
cd source_code
```

### B. Menyiapkan Database

1. Buka XAMPP Control Panel.
2. Jalankan Apache dan MySQL.
3. Buka phpMyAdmin melalui browser dengan alamat:

```text
http://localhost/phpmyadmin
```

4. Buat dua database baru dengan nama:
   - `chinook`
   - `classicmodels`

5. Pilih database `chinook`, kemudian buka menu Import dan masukkan file `chinook.sql`.
6. Lakukan hal yang sama pada database `classicmodels` menggunakan file `classicmodels.sql`.

Pastikan kedua database berhasil diimpor sebelum menjalankan aplikasi.

### C. Konfigurasi Koneksi Database

Buka file `.env` dan sesuaikan konfigurasi dengan pengaturan MySQL pada perangkat yang digunakan.

Contoh konfigurasi:

```env
DB_USER=root
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=3306
```

Jika MySQL menggunakan password, isi bagian `DB_PASSWORD` sesuai password yang digunakan.

File `.env` berisi konfigurasi koneksi database dan tidak boleh dibagikan secara sembarangan.

### D. Instalasi Library Python

Pastikan terminal berada di dalam folder `source_code`, kemudian jalankan perintah:

```bash
pip install -r requirements.txt
```

Perintah tersebut digunakan untuk menginstal seluruh library yang dibutuhkan aplikasi.

## 6. Menjalankan Aplikasi

Setelah database berhasil diimpor dan konfigurasi selesai, jalankan aplikasi menggunakan perintah:

```bash
streamlit run app.py
```

Aplikasi akan terbuka melalui browser dengan alamat lokal Streamlit, biasanya:

```text
http://localhost:8501
```

Pengguna dapat memilih dashboard Chinook atau Classicmodels melalui navigasi halaman aplikasi.

## 7. Fitur Dashboard

### A. Dashboard Chinook

Dashboard Chinook digunakan untuk menganalisis penjualan musik digital, dengan fitur:
- KPI total pendapatan, jumlah transaksi, dan rata-rata transaksi.
- Filter negara pelanggan dan genre musik.
- Visualisasi pendapatan berdasarkan genre.
- Visualisasi tren pendapatan bulanan.
- Visualisasi jumlah transaksi berdasarkan negara.
- Tabel 10 pelanggan dengan total pembelian tertinggi.
- Insight mengenai genre, negara, dan pelanggan dengan nilai tertinggi.

### B. Dashboard Classicmodels

Dashboard Classicmodels digunakan untuk menganalisis kinerja penjualan produk retail, dengan fitur:
- KPI jumlah pesanan, total penjualan, dan jumlah unit terjual.
- Filter negara pelanggan dan lini produk.
- Visualisasi penjualan berdasarkan lini produk.
- Visualisasi tren penjualan bulanan.
- Visualisasi 10 produk dengan penjualan tertinggi.
- Tabel 10 pelanggan dengan total pembelian tertinggi.
- Insight mengenai lini produk, produk, dan pelanggan dengan nilai tertinggi.

## 8. Query SQL

Query SQL yang digunakan dalam proyek disimpan pada folder `queries`.

Query tersebut mencakup pengolahan data menggunakan:
- JOIN
- SUM, COUNT, AVG, MIN, dan MAX
- GROUP BY
- ORDER BY
- WHERE
- HAVING

Query digunakan untuk memperoleh informasi yang diperlukan dalam penyusunan KPI, visualisasi, tabel analisis, dan insight pada dashboard.

## 9. Sumber Database

Database yang digunakan dalam proyek ini adalah:
1. Chinook Database.
2. Classicmodels Database.

File SQL untuk kedua database disediakan pada folder `database` atau disertakan bersama source code proyek. File tersebut dapat diimpor melalui phpMyAdmin sesuai petunjuk pada bagian instalasi database.
