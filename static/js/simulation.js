/* ============================================================
   simulation.js
   Menjalankan simulasi perpindahan state DFA secara animatif
   berdasarkan input pengguna, memanggil endpoint /api/simulate
   ============================================================ */

document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("simulation-form");
  if (!form) return;

  const input = document.getElementById("simulation-input");
  const trackEl = document.getElementById("simulation-track");
  const logEl = document.getElementById("simulation-log");
  const resultBox = document.getElementById("simulation-result");
  const playBtn = document.getElementById("btn-play-simulation");
  const exampleButtons = document.querySelectorAll(".btn-example-nomor");

  let currentTrace = [];
  let playTimer = null;

  exampleButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      input.value = btn.dataset.nomor;
      form.requestSubmit();
    });
  });

  form.addEventListener("submit", async function (e) {
    e.preventDefault();
    clearInterval(playTimer);

    const nomor = input.value.trim();
    trackEl.innerHTML = "";
    logEl.innerHTML = "";
    resultBox.innerHTML = "";

    try {
      const res = await fetch("/api/simulate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ nomor_bpjs: nomor }),
      });
      const data = await res.json();
      currentTrace = data.trace;
      renderStaticTrack(data);
      renderResult(data);
      if (playBtn) playBtn.disabled = currentTrace.length === 0;
    } catch (err) {
      resultBox.innerHTML = `<div class="result-panel rejected">Terjadi kesalahan saat memproses simulasi.</div>`;
    }
  });

  function renderStaticTrack(data) {
    // Tampilkan seluruh state yang dilalui secara berurutan (statis dulu)
    const states = [data.trace.length ? data.trace[0].current_state : "q0", ...data.trace.map((s) => s.next_state)];
    trackEl.innerHTML = states
      .map((st, i) => {
        let cls = "state-node";
        if (st === "q0" && i === 0) cls += " start";
        if (st === "qtrap") cls += " trap";
        if (st === `q13`) cls += " accept";
        const arrow = i < states.length - 1
          ? `<span class="state-arrow mx-2">&#8594; <span class="d-block text-center">${data.trace[i] ? data.trace[i].input_symbol : ""}</span></span>`
          : "";
        return `<span class="${cls}" data-index="${i}">${st}</span>${arrow}`;
      })
      .join("");
  }

  function renderResult(data) {
    const cls = data.diterima ? "accepted" : "rejected";
    const badge = data.diterima
      ? '<span class="badge-accept-custom">DITERIMA</span>'
      : '<span class="badge-reject-custom">DITOLAK</span>';
    resultBox.innerHTML = `
      <div class="result-panel ${cls}">
        <div class="d-flex align-items-center gap-2 mb-2">${badge}
          <span class="font-mono text-muted-custom">final state: ${data.final_state}</span>
        </div>
        <p class="mb-0">${data.alasan}</p>
      </div>`;

    logEl.innerHTML = data.trace
      .map(
        (s) => `
      <div class="d-flex justify-content-between align-items-center border-bottom py-2 px-1">
        <span class="step-number">langkah ${s.step}</span>
        <span class="font-mono">${s.current_state} &#8594; <strong>${s.input_symbol}</strong> &#8594; ${s.next_state}</span>
        <span>${s.is_valid_symbol ? "&#10003;" : "&#10007;"}</span>
      </div>`
      )
      .join("");
  }

  // --- Tombol "Putar Animasi": highlight node satu per satu ---
  if (playBtn) {
    playBtn.addEventListener("click", function () {
      const nodes = trackEl.querySelectorAll(".state-node");
      nodes.forEach((n) => n.classList.remove("active"));
      let i = 0;
      clearInterval(playTimer);
      playTimer = setInterval(() => {
        nodes.forEach((n) => n.classList.remove("active"));
        if (i < nodes.length) {
          nodes[i].classList.add("active");
          nodes[i].scrollIntoView({ behavior: "smooth", inline: "center", block: "nearest" });
          i++;
        } else {
          clearInterval(playTimer);
        }
      }, 550);
    });
  }
});
