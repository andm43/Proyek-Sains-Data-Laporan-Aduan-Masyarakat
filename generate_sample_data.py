"""Membuat data contoh (fiktif) untuk menjalankan dashboard tanpa data asli SP4N-LAPOR.

Struktur kolom mengikuti ekspor SP4N-LAPOR, tetapi seluruh isi dibuat acak:
tidak ada nama, NIK, nomor telepon, atau email warga.
"""
import random
from datetime import datetime, timedelta

import pandas as pd

random.seed(42)
N = 400

KATEGORI = {
    "Jalan Berlubang": ("Dinas Pekerjaan Umum Dan Tata Ruang Kab. Bandung",
                        "Jalan di sekitar permukiman berlubang dan membahayakan pengendara, mohon segera diperbaiki."),
    "Penerangan Jalan": ("Dinas Perhubungan Kab. Bandung",
                         "Lampu penerangan jalan mati sejak beberapa minggu sehingga jalan gelap pada malam hari."),
    "Pencemaran Lingkungan": ("Dinas Lingkungan Hidup Kab. Bandung",
                              "Terdapat pembuangan limbah ke sungai yang menimbulkan bau tidak sedap di sekitar warga."),
    "Administrasi Kependudukan Dan Pencatatan Sipil": ("Dinas Kependudukan Dan Pencatatan Sipil Kabupaten Bandung",
                                                       "Pengurusan dokumen kependudukan belum selesai melewati waktu yang dijanjikan."),
    "Bantuan Sosial": ("Dinas Sosial Kabupaten Bandung",
                       "Mohon informasi mengenai penyaluran bantuan sosial yang belum diterima warga."),
    "Drainase (Gorong-Gorong/Parit)": ("Dinas Pekerjaan Umum Dan Tata Ruang Kab. Bandung",
                                       "Saluran air tersumbat sehingga terjadi genangan saat hujan."),
    "Ketertiban Umum": ("Pemerintah Kabupaten Bandung",
                        "Pedagang berjualan di badan jalan sehingga menyebabkan kemacetan."),
    "Pendidikan": ("Dinas Pendidikan Bandung",
                   "Mohon kejelasan informasi pendaftaran peserta didik baru di wilayah kami."),
    "Kesehatan": ("Dinas Kesehatan Kab. Bandung",
                  "Pelayanan di fasilitas kesehatan terasa lambat dan antrean sangat panjang."),
    "Topik Lainnya": ("Tidak Diketahui", "Laporan umum terkait pelayanan publik di wilayah Kabupaten Bandung."),
}
KLASIFIKASI = (["Pengaduan Berkadar Pengawasan"] * 6 + ["Pengaduan Tidak Berkadar Pengawasan"] * 3
               + ["Permintaan Informasi", "Aspirasi"])
SUMBER = ["Website"] * 6 + ["Android"] * 3 + ["Hotline Service", "Instagram", "SMS"]
STATUS = ([("Ditutup Oleh Sistem", "Selesai")] * 14 + [("Ditutup Oleh Admin", "Selesai")] * 3
          + [("Menunggu Kelengkapan Informasi", "Menunggu")] + [("Diproses", "Diproses")]
          + [("Belum Terverifikasi", "Belum Terverifikasi")])

kecamatan = pd.read_csv("data_gis_kecamatan_improved.csv")["kecamatan"].tolist()
start = datetime(2021, 1, 1)

rows = []
for i in range(N):
    kategori = random.choice(list(KATEGORI))
    dinas, isi = KATEGORI[kategori]
    status, status_final = random.choice(STATUS)
    tgl = start + timedelta(days=random.randint(0, 4 * 365 - 1), seconds=random.randint(0, 86399))
    rows.append({
        "tracking_id": str(9000000 + i),
        "tanggal_masuk": tgl.date(),
        "waktu_masuk": tgl.strftime("%H:%M:%S"),
        "klasifikasi": random.choice(KLASIFIKASI),
        "id_kategori": list(KATEGORI).index(kategori) + 1,
        "kategori": kategori,
        "judul": f"{kategori} (contoh)",
        "isi_laporan_awal": isi,
        "isi_laporan_akhir": "Laporan telah ditindaklanjuti oleh instansi terkait." if status_final == "Selesai" else "-",
        "sumber_laporan": random.choice(SUMBER),
        "instansi_induk": "Pemerintah Kabupaten Bandung",
        "dinas_tujuan": dinas,
        "status": status,
        "alasan_tunda": "-",
        "provinsi": "Jawa Barat",
        "kota_kabupaten": "Bandung",
        "status_final": status_final,
        "kecamatan_final": random.choice(kecamatan),
    })

pd.DataFrame(rows).to_csv("data_contoh_pengaduan.csv", index=False)
print(f"data_contoh_pengaduan.csv dibuat: {N} baris fiktif")
