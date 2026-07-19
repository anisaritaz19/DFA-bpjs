"""
app.py
======
Entry point aplikasi Flask - Implementasi DFA untuk Validasi Nomor BPJS
Kesehatan Berbasis Web.

Menjalankan secara lokal:
    python app.py

Aplikasi otomatis siap untuk di-deploy ke Railway (lihat Procfile).
"""

import os
from flask import Flask

from routes.main_routes import main_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dfa-bpjs-secret-key-dev")
    app.config["JSON_SORT_KEYS"] = False

    app.register_blueprint(main_bp)

    @app.context_processor
    def inject_globals():
        return {"nama_aplikasi": "DFA BPJS Validator", "tahun_sekarang": 2026}

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug_mode = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
