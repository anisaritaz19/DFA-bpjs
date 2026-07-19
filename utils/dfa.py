"""
utils/dfa.py
============
Implementasi murni Deterministic Finite Automata (DFA) untuk memvalidasi
format Nomor BPJS Kesehatan.

Definisi formal DFA (5-tuple): M = (Q, Sigma, delta, q0, F)

    Q      : himpunan berhingga state           -> {q0, q1, ..., q13, qtrap}
    Sigma  : himpunan alfabet input              -> {'0', '1', ..., '9'}
    delta  : fungsi transisi Q x Sigma -> Q
    q0     : state awal                          -> q0
    F      : himpunan state penerimaan (accept)  -> {q13}

Aturan format Nomor BPJS Kesehatan yang divalidasi pada proyek ini:
    - Panjang string harus TEPAT 13 karakter
    - Seluruh karakter harus berupa digit numerik (0-9)
    - Tidak boleh mengandung spasi, huruf, atau simbol lain

Catatan penting: implementasi ini TIDAK menggunakan regular expression
(re.match, dsb). Validasi murni dijalankan lewat fungsi transisi state
per karakter, sebagaimana definisi formal DFA.
"""

from typing import Dict, List, Tuple


class DFAStep:
    """Merepresentasikan satu langkah transisi (dipakai untuk simulasi/trace)."""

    def __init__(self, step_index: int, current_state: str, input_symbol: str,
                 next_state: str, is_valid_symbol: bool):
        self.step_index = step_index
        self.current_state = current_state
        self.input_symbol = input_symbol
        self.next_state = next_state
        self.is_valid_symbol = is_valid_symbol

    def to_dict(self) -> Dict:
        return {
            "step": self.step_index,
            "current_state": self.current_state,
            "input_symbol": self.input_symbol,
            "next_state": self.next_state,
            "is_valid_symbol": self.is_valid_symbol,
        }


class BPJSDFA:
    """
    DFA untuk validasi Nomor BPJS Kesehatan (13 digit numerik).

    Struktur state:
        q0            -> state awal, belum ada digit dibaca
        q1 .. q12     -> state antara, sudah membaca 1..12 digit valid
        q13           -> state PENERIMAAN (accept), sudah membaca tepat 13 digit
        qtrap         -> state PENOLAKAN (reject/trap), sekali masuk tidak
                          pernah keluar lagi (dead state)
    """

    PANJANG_VALID = 13
    TRAP_STATE = "qtrap"
    START_STATE = "q0"
    ACCEPT_STATE = f"q{PANJANG_VALID}"

    def __init__(self):
        self.alphabet: List[str] = [str(d) for d in range(10)]  # Sigma = {0..9}
        self.states: List[str] = [f"q{i}" for i in range(self.PANJANG_VALID + 1)] + [self.TRAP_STATE]
        self.start_state: str = self.START_STATE
        self.accept_states: List[str] = [self.ACCEPT_STATE]
        self.transition_table: Dict[Tuple[str, str], str] = self._build_transition_table()

    # ------------------------------------------------------------------
    # Fungsi transisi (delta)
    # ------------------------------------------------------------------
    def _build_transition_table(self) -> Dict[Tuple[str, str], str]:
        """
        Membangun delta: Q x Sigma -> Q secara eksplisit (bukan regex).
        """
        table: Dict[Tuple[str, str], str] = {}

        # q0 .. q12 : jika membaca digit, maju satu state
        for i in range(0, self.PANJANG_VALID):
            current = f"q{i}"
            nxt = f"q{i + 1}"
            for simbol in self.alphabet:
                table[(current, simbol)] = nxt

        # q13 (accept): kalau masih ada digit tambahan -> kepanjangan -> trap
        for simbol in self.alphabet:
            table[(self.ACCEPT_STATE, simbol)] = self.TRAP_STATE

        # qtrap: dead state, semua transisi kembali ke qtrap
        for simbol in self.alphabet:
            table[(self.TRAP_STATE, simbol)] = self.TRAP_STATE

        return table

    def delta(self, state: str, symbol: str) -> str:
        """
        delta(q, a) -> q'
        Jika simbol input di luar alfabet (Sigma), langsung menuju qtrap.
        """
        if symbol not in self.alphabet:
            return self.TRAP_STATE
        return self.transition_table.get((state, symbol), self.TRAP_STATE)

    # ------------------------------------------------------------------
    # Eksekusi DFA
    # ------------------------------------------------------------------
    def run(self, input_string: str) -> Dict:
        """
        Menjalankan DFA terhadap input_string karakter demi karakter dan
        mengembalikan hasil lengkap: status diterima/ditolak, alasan,
        serta jejak (trace) setiap transisi untuk keperluan simulasi.
        """
        trace: List[DFAStep] = []
        current_state = self.start_state

        if input_string is None:
            input_string = ""

        for idx, symbol in enumerate(input_string):
            is_valid_symbol = symbol in self.alphabet
            next_state = self.delta(current_state, symbol)
            trace.append(DFAStep(idx + 1, current_state, symbol, next_state, is_valid_symbol))
            current_state = next_state
            if current_state == self.TRAP_STATE:
                # tetap lanjut membaca sisa string agar trace lengkap,
                # tapi state akan tetap di qtrap (dead state)
                continue

        is_accepted = current_state in self.accept_states
        reason = self._determine_reason(input_string, current_state, trace)

        return {
            "input": input_string,
            "panjang_input": len(input_string),
            "final_state": current_state,
            "diterima": is_accepted,
            "alasan": reason,
            "trace": [s.to_dict() for s in trace],
            "jumlah_langkah": len(trace),
        }

    def _determine_reason(self, input_string: str, final_state: str, trace: List[DFAStep]) -> str:
        if final_state in self.accept_states:
            return (f"Input diterima. String terdiri dari tepat {self.PANJANG_VALID} digit "
                    f"numerik dan mencapai state penerimaan {self.ACCEPT_STATE}.")

        # Cari simbol tidak valid pertama (bukan digit)
        for step in trace:
            if not step.is_valid_symbol:
                return (f"Input ditolak. Karakter '{step.input_symbol}' pada posisi ke-{step.step_index} "
                        f"bukan merupakan anggota alfabet Sigma = {{0-9}}, sehingga DFA berpindah ke "
                        f"state jebakan (trap state) {self.TRAP_STATE}.")

        if len(input_string) < self.PANJANG_VALID:
            return (f"Input ditolak. Panjang string hanya {len(input_string)} digit, kurang dari "
                    f"{self.PANJANG_VALID} digit yang disyaratkan, sehingga DFA berhenti di state "
                    f"{final_state} yang bukan state penerimaan.")

        if len(input_string) > self.PANJANG_VALID:
            return (f"Input ditolak. Panjang string {len(input_string)} digit, melebihi "
                    f"{self.PANJANG_VALID} digit yang disyaratkan, sehingga DFA berpindah ke "
                    f"state jebakan (trap state) {self.TRAP_STATE}.")

        return f"Input ditolak. DFA berhenti pada state {final_state} yang bukan merupakan state penerimaan."

    # ------------------------------------------------------------------
    # Representasi untuk ditampilkan di halaman State Diagram / Simulation
    # ------------------------------------------------------------------
    def get_formal_definition(self) -> Dict:
        return {
            "Q": self.states,
            "Sigma": self.alphabet,
            "q0": self.start_state,
            "F": self.accept_states,
            "jumlah_state": len(self.states),
        }

    def get_transition_table_grouped(self) -> List[Dict]:
        """
        Mengelompokkan transisi untuk ditampilkan sebagai tabel ringkas
        (0-9 digit -> next state) per state, karena semua digit punya
        perilaku sama pada tiap state.
        """
        rows = []
        for state in self.states:
            # ambil salah satu representasi transisi (semua digit identik)
            contoh_next = self.delta(state, "0")
            keterangan = ""
            if state == self.start_state:
                keterangan = "State awal"
            if state in self.accept_states:
                keterangan = "State penerimaan (accept)"
            if state == self.TRAP_STATE:
                keterangan = "State jebakan (reject/dead state)"
            rows.append({
                "state": state,
                "on_digit_0_9": contoh_next,
                "keterangan": keterangan,
            })
        return rows

    def get_simple_state_diagram_edges(self) -> List[Dict]:
        """
        Edge list disederhanakan (label '0-9' menggantikan 10 transisi identik)
        untuk digambar sebagai diagram state pada halaman State Diagram.
        """
        edges = []
        for i in range(0, self.PANJANG_VALID):
            edges.append({"from": f"q{i}", "to": f"q{i + 1}", "label": "0-9"})
        edges.append({"from": self.ACCEPT_STATE, "to": self.TRAP_STATE, "label": "0-9 (kepanjangan)"})
        edges.append({"from": self.TRAP_STATE, "to": self.TRAP_STATE, "label": "0-9 / lainnya"})
        return edges


# Instance tunggal (singleton) yang dipakai oleh seluruh route
bpjs_dfa = BPJSDFA()
