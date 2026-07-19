"""
routes/main_routes.py
======================
Blueprint utama yang menangani seluruh halaman website:
Home, About DFA, BPJS Validator, DFA Simulation, State Diagram,
Documentation, dan Contact.
"""

from flask import Blueprint, render_template, request, jsonify

from utils.dfa import bpjs_dfa
from data.examples import CONTOH_NOMOR_BPJS, RIWAYAT_VALIDASI, simpan_riwayat

main_bp = Blueprint("main", __name__)


# ----------------------------------------------------------------------
# HOME
# ----------------------------------------------------------------------
@main_bp.route("/")
def home():
    definisi = bpjs_dfa.get_formal_definition()
    return render_template("home.html", definisi=definisi)


# ----------------------------------------------------------------------
# ABOUT DFA
# ----------------------------------------------------------------------
@main_bp.route("/about-dfa")
def about_dfa():
    definisi = bpjs_dfa.get_formal_definition()
    return render_template("about_dfa.html", definisi=definisi)


# ----------------------------------------------------------------------
# BPJS VALIDATOR
# ----------------------------------------------------------------------
@main_bp.route("/bpjs-validator", methods=["GET", "POST"])
def bpjs_validator():
    hasil = None
    input_nomor = ""

    if request.method == "POST":
        input_nomor = request.form.get("nomor_bpjs", "").strip()
        hasil = bpjs_dfa.run(input_nomor)
        simpan_riwayat({
            "input": hasil["input"],
            "diterima": hasil["diterima"],
            "alasan": hasil["alasan"],
        })

    return render_template(
        "bpjs_validator.html",
        hasil=hasil,
        input_nomor=input_nomor,
        contoh_nomor=CONTOH_NOMOR_BPJS,
        riwayat=RIWAYAT_VALIDASI,
    )


@main_bp.route("/api/validate", methods=["POST"])
def api_validate():
    """Endpoint AJAX untuk validasi tanpa reload halaman (dipakai oleh main.js)."""
    payload = request.get_json(silent=True) or {}
    input_nomor = str(payload.get("nomor_bpjs", "")).strip()
    hasil = bpjs_dfa.run(input_nomor)
    simpan_riwayat({
        "input": hasil["input"],
        "diterima": hasil["diterima"],
        "alasan": hasil["alasan"],
    })
    return jsonify(hasil)


# ----------------------------------------------------------------------
# DFA SIMULATION
# ----------------------------------------------------------------------
@main_bp.route("/dfa-simulation")
def dfa_simulation():
    definisi = bpjs_dfa.get_formal_definition()
    tabel_transisi = bpjs_dfa.get_transition_table_grouped()
    return render_template(
        "dfa_simulation.html",
        definisi=definisi,
        tabel_transisi=tabel_transisi,
        contoh_nomor=CONTOH_NOMOR_BPJS,
    )


@main_bp.route("/api/simulate", methods=["POST"])
def api_simulate():
    """Endpoint AJAX yang mengembalikan trace langkah-per-langkah untuk animasi simulasi."""
    payload = request.get_json(silent=True) or {}
    input_nomor = str(payload.get("nomor_bpjs", "")).strip()
    hasil = bpjs_dfa.run(input_nomor)
    return jsonify(hasil)


# ----------------------------------------------------------------------
# STATE DIAGRAM
# ----------------------------------------------------------------------
@main_bp.route("/state-diagram")
def state_diagram():
    definisi = bpjs_dfa.get_formal_definition()
    edges = bpjs_dfa.get_simple_state_diagram_edges()
    tabel_transisi = bpjs_dfa.get_transition_table_grouped()
    return render_template(
        "state_diagram.html",
        definisi=definisi,
        edges=edges,
        tabel_transisi=tabel_transisi,
    )


# ----------------------------------------------------------------------
# DOCUMENTATION
# ----------------------------------------------------------------------
@main_bp.route("/documentation")
def documentation():
    return render_template("documentation.html")


# ----------------------------------------------------------------------
# CONTACT
# ----------------------------------------------------------------------
@main_bp.route("/contact", methods=["GET", "POST"])
def contact():
    terkirim = False
    if request.method == "POST":
        # Tidak menggunakan database - hanya menampilkan konfirmasi terkirim
        terkirim = True
    return render_template("contact.html", terkirim=terkirim)


# ----------------------------------------------------------------------
# ERROR HANDLERS
# ----------------------------------------------------------------------
@main_bp.app_errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404
