# Dashboard Monitoring Pengaduan SP4N-LAPOR Kabupaten Bandung

Dashboard Streamlit untuk memantau pengaduan masyarakat SP4N-LAPOR! Kabupaten Bandung periode 2021-2024.

Dashboard ini saya usulkan dan bangun saat kerja praktik di Bidang Aplikasi Informatika (APTIKA) Dinas Komunikasi, Informatika, Statistik dan Persandian Kabupaten Bandung (Agustus-Oktober 2025), lalu dipresentasikan kepada pegawai Diskominfo. Setelah kerja praktik, dashboard dikembangkan lagi bersama tim untuk proyek mata kuliah Proyek Sains Data.

## Fitur

- Kartu KPI: total laporan, laporan terlambat (overdue), tingkat penyelesaian, dan isu terbanyak
- Tren laporan masuk per bulan dan lima instansi dengan laporan terbanyak
- Papan kontrol laporan yang masih diproses, dengan label prioritas berdasarkan kata kunci dan sisa waktu
- Peta sebaran pengaduan per kecamatan
- AI Insight dengan Google Gemini API untuk merangkum tren pengaduan dan memberi usulan tindak lanjut

## Tentang data

Data asli SP4N-LAPOR **tidak disertakan** karena isi laporan memuat data pribadi warga.
Repositori ini memakai `data_contoh_pengaduan.csv`, yaitu 400 baris data fiktif dengan struktur kolom yang sama, dibuat oleh `generate_sample_data.py`.
`data_gis_kecamatan_improved.csv` hanya berisi jumlah laporan dan koordinat per kecamatan.

## Menjalankan

```bash
pip install -r requirements.txt
python generate_sample_data.py   # opsional, membuat ulang data contoh
streamlit run app.py
```

Fitur AI Insight membutuhkan API key Gemini. Salin `.streamlit/secrets.toml.example` menjadi `.streamlit/secrets.toml`, lalu isi `GEMINI_API_KEY`. Tanpa API key, bagian dashboard lainnya tetap berjalan.

## Teknologi

Python, Streamlit, pandas, Plotly, Google Gemini API
