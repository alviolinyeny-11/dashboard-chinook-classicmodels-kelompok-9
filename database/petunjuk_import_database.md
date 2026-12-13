# Petunjuk Import Database

## 1. Persiapan

Sebelum menjalankan dashboard, pastikan perangkat sudah memiliki:
- XAMPP.
- Python.
- Browser.
- phpMyAdmin.

Jalankan Apache dan MySQL melalui XAMPP Control Panel.

## 2. Import Database Chinook

1. Buka browser.
2. Akses `http://localhost/phpmyadmin`.
3. Pilih menu **New** untuk membuat database baru.
4. Masukkan nama database `chinook`.
5. Klik **Create**.
6. Pilih database `chinook` yang sudah dibuat.
7. Buka menu **Import**.
8. Pilih file `chinook.sql`.
9. Klik **Import** atau **Go**.
10. Tunggu hingga proses import selesai.

## 3. Import Database Classicmodels

1. Kembali ke halaman utama phpMyAdmin.
2. Pilih menu **New**.
3. Masukkan nama database `classicmodels`.
4. Klik **Create**.
5. Pilih database `classicmodels`.
6. Buka menu **Import**.
7. Pilih file `classicmodels.sql`.
8. Klik **Import** atau **Go**.
9. Tunggu hingga proses import selesai.

## 4. Menjalankan Dashboard

Setelah kedua database berhasil diimpor:

1. Pastikan MySQL pada XAMPP masih berjalan.
2. Buka folder `source_code` melalui VS Code.
3. Pastikan konfigurasi koneksi database pada file `.env` sudah sesuai dengan pengaturan MySQL masing-masing.
4. Buka terminal VS Code.
5. Jalankan perintah:

```bash
pip install -r requirements.txt
```

6. Jalankan dashboard dengan perintah:

```bash
streamlit run app.py
```

7. Dashboard dapat diakses melalui browser sesuai alamat lokal yang ditampilkan oleh Streamlit.

## 5. Catatan

Pastikan nama database, nama tabel, serta konfigurasi koneksi sesuai dengan kebutuhan aplikasi. File `.env` harus dibuat sendiri berdasarkan `.env.example` dan tidak dibagikan karena dapat berisi informasi konfigurasi pribadi.