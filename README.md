# Kajian SO Mobile dan Embedded

Repositori ini berisi program sederhana untuk mengambil informasi perangkat Android menggunakan Android Debug Bridge (ADB) melalui skrip Python.

## Isi repositori

- `monitoring_android.py` — kode Python untuk menjalankan perintah ADB.
- `Dokumentasi/01_kode_program.png` — tangkapan layar kode program dari Nano.
- `Dokumentasi/02_output_program.png` — tangkapan layar output program yang dijalankan.

## Kebutuhan

- Python 3
- Android Debug Bridge (ADB) terpasang pada komputer/lingkungan Ubuntu
- Perangkat Android terhubung melalui USB
- USB debugging aktif dan perangkat telah memberikan izin debugging
- Perangkat terdeteksi saat menjalankan `adb devices`

## Cara menjalankan

Dari direktori repositori, jalankan:

```bash
python3 monitoring_android.py
```

Skrip mengambil informasi merek, model, versi Android, API level, RAM, jumlah CPU, baterai, dan penyimpanan melalui perintah ADB.

## Dokumentasi pengujian

Screenshot yang disertakan merupakan bukti kode dan output yang dikirim untuk dokumentasi proyek. Output yang ditampilkan bergantung pada kondisi perangkat saat program dijalankan.
