"""
data/examples.py
=================
Data contoh statis (tanpa database) untuk kebutuhan demo pada halaman
BPJS Validator dan DFA Simulation.
"""

CONTOH_NOMOR_BPJS = [
    {"nomor": "0001234567890", "keterangan": "Contoh valid - 13 digit numerik", "status_harapan": "diterima"},
    {"nomor": "0009876543211", "keterangan": "Contoh valid - 13 digit numerik", "status_harapan": "diterima"},
    {"nomor": "123456789", "keterangan": "Tidak valid - kurang dari 13 digit", "status_harapan": "ditolak"},
    {"nomor": "00012345678901", "keterangan": "Tidak valid - lebih dari 13 digit", "status_harapan": "ditolak"},
    {"nomor": "0001234A67890", "keterangan": "Tidak valid - mengandung huruf", "status_harapan": "ditolak"},
    {"nomor": "0001 2345 6789", "keterangan": "Tidak valid - mengandung spasi", "status_harapan": "ditolak"},
]

RIWAYAT_VALIDASI: list = []  # menyimpan hasil validasi selama sesi berjalan (in-memory, bukan DB)

MAX_RIWAYAT = 8


def simpan_riwayat(hasil: dict) -> None:
    """Menyimpan hasil validasi terbaru ke riwayat in-memory (maks MAX_RIWAYAT item)."""
    RIWAYAT_VALIDASI.insert(0, hasil)
    del RIWAYAT_VALIDASI[MAX_RIWAYAT:]
