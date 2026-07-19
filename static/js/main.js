/* ============================================================
   main.js
   Animasi umum: navbar on scroll, scroll-reveal, smooth scroll
   ============================================================ */

document.addEventListener("DOMContentLoaded", function () {
  // --- Navbar shadow saat scroll ---
  const navbar = document.querySelector(".navbar-custom");
  if (navbar) {
    window.addEventListener("scroll", function () {
      if (window.scrollY > 12) {
        navbar.style.boxShadow = "0 4px 20px rgba(35,32,25,0.07)";
      } else {
        navbar.style.boxShadow = "none";
      }
    });
  }

  // --- Scroll reveal sederhana ---
  const revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && revealEls.length) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    revealEls.forEach((el) => observer.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add("is-visible"));
  }

  // --- Tandai nav-link aktif berdasarkan path saat ini ---
  const currentPath = window.location.pathname;
  document.querySelectorAll(".nav-link-custom").forEach((link) => {
    if (link.getAttribute("href") === currentPath) {
      link.classList.add("active");
    }
  });

  // --- Auto-dismiss alert (jika ada) ---
  document.querySelectorAll(".alert-auto-dismiss").forEach((alertEl) => {
    setTimeout(() => {
      alertEl.style.transition = "opacity 0.5s ease";
      alertEl.style.opacity = "0";
      setTimeout(() => alertEl.remove(), 500);
    }, 4000);
  });
});
