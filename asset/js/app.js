// Navigation commune à toutes les pages.
document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector(".nav-toggle");
  const navLinks = document.getElementById("navLinks");

  if (!toggle || !navLinks) return;

  function setMenuOpen(open) {
    navLinks.classList.toggle("active", open);
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    toggle.querySelector("span").textContent = open ? "✕" : "☰";
  }

  toggle.addEventListener("click", () => {
    setMenuOpen(toggle.getAttribute("aria-expanded") !== "true");
  });

  navLinks.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => setMenuOpen(false));
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
      setMenuOpen(false);
      toggle.focus();
    }
  });

  // Un passage du mode compact au mode large ne laisse pas le menu ouvert.
  const wideScreen = window.matchMedia("(min-width: 1501px)");
  wideScreen.addEventListener("change", () => setMenuOpen(false));
});
