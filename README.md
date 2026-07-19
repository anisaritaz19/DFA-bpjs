# DFA BPJS Validator

Implementasi **Deterministic Finite Automata (DFA)** untuk validasi format Nomor BPJS Kesehatan berbasis web, menggunakan **Flask, Jinja2, dan Bootstrap 5**.

Proyek ini dibuat sebagai Ujian Akhir Semester (UAS) mata kuliah **Teori Bahasa dan Otomata**.

## Studi Kasus

**Judul:** Implementasi Deterministic Finite Automata (DFA) untuk Validasi Format Nomor BPJS Kesehatan Berbasis Web Menggunakan Flask.

Nomor BPJS Kesehatan divalidasi menggunakan DFA murni (bukan regular expression) dengan definisi formal 5-tuple:

```
M = (Q, Sigma, delta, q0, F)

Q     = {q0, q1, ..., q13, qtrap}   -> 15 state
Sigma = {0, 1, 2, ..., 9}           -> alfabet digit
delta : Q x Sigma -> Q              -> fungsi transisi eksplisit
q0    = q0                          -> state awal
F     = {q13}                       -> state penerimaan
```

Aturan validasi: string diterima **jika dan hanya jika** terdiri dari tepat 13 karakter, dan seluruh karakter adalah digit numerik (0-9).

## Fitur

- Halaman **Home** — pengantar proyek
- Halaman **About DFA** — penjelasan konsep DFA, 5-tuple, dan perbandingan dengan otomata lain
- Halaman **BPJS Validator** — form validasi nomor BPJS dengan hasil & alasan lengkap
- Halaman **DFA Simulation** — simulasi animasi perpindahan state langkah-per-langkah (AJAX)
- Halaman **State Diagram** — diagram state SVG dan tabel transisi lengkap
- Halaman **Documentation** — dokumentasi teknis & endpoint API
- Halaman **Contact** — formulir kontak
- Desain responsif (desktop, tablet, mobile) dengan animasi halus (hover, fade, smooth scroll)
- Tanpa database — seluruh data contoh menggunakan struktur Python statis/in-memory

## Struktur Proyek

```
dfa_bpjs/
├── app.py                     # Entry point Flask
├── requirements.txt
├── Procfile
├── runtime.txt
├── railway.json
├── README.md
├── routes/
│   └── main_routes.py         # Seluruh route/halaman
├── utils/
│   └── dfa.py                 # Implementasi kelas BPJSDFA (5-tuple, delta, run)
├── data/
│   └── examples.py            # Data contoh & riwayat in-memory
├── templates/
│   ├── base.html               # Layout dasar (Jinja2 inheritance)
│   ├── home.html
│   ├── about_dfa.html
│   ├── bpjs_validator.html
│   ├── dfa_simulation.html
│   ├── state_diagram.html
│   ├── documentation.html
│   ├── contact.html
│   └── 404.html
└── static/
    ├── css/style.css
    └── js/
        ├── main.js
        └── simulation.js
```

## Menjalankan Secara Lokal

```bash
# 1. Clone repository
git clone <url-repo-anda>
cd dfa_bpjs

# 2. Buat virtual environment (opsional tapi disarankan)
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Jalankan aplikasi
python app.py
```

Aplikasi akan berjalan di `http://localhost:5000`.

## Deploy ke Railway

Project ini sudah menyertakan `Procfile`, `runtime.txt`, dan `railway.json`, sehingga siap di-deploy tanpa konfigurasi tambahan:

1. Push seluruh project ke repository GitHub publik
2. Login ke [Railway](https://railway.app) → **New Project** → **Deploy from GitHub Repo**
3. Pilih repository ini — Railway otomatis mendeteksi Python (Nixpacks) dan menjalankan perintah pada `Procfile`
4. Setelah deploy selesai, arahkan domain `.my.id` Anda ke Railway melalui custom domain di dashboard Railway

## Endpoint API

| Method | Endpoint | Deskripsi |
|---|---|---|
| GET | `/` | Halaman Home |
| GET | `/about-dfa` | Penjelasan konsep DFA |
| GET/POST | `/bpjs-validator` | Form validasi Nomor BPJS |
| POST | `/api/validate` | Validasi via AJAX (JSON) |
| GET | `/dfa-simulation` | Halaman simulasi interaktif |
| POST | `/api/simulate` | Trace simulasi step-by-step (JSON) |
| GET | `/state-diagram` | Diagram & tabel transisi DFA |
| GET/POST | `/contact` | Formulir kontak |

## Teknologi

- **Backend:** Python 3.11, Flask 3
- **Template Engine:** Jinja2 (template inheritance)
- **Frontend:** HTML5, CSS3 (custom design tokens), JavaScript (vanilla, fetch API)
- **UI Framework:** Bootstrap 5.3
- **Deployment:** Gunicorn + Railway (Nixpacks)

## Lisensi

Proyek ini dibuat untuk keperluan akademik (UAS Teori Bahasa dan Otomata).
