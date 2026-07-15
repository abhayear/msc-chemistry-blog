document.addEventListener("DOMContentLoaded", () => {
  initFilters();
});

function initFilters() {
  const buttons = document.querySelectorAll(".filter-btn");
  const cards = document.querySelectorAll(".article-card");
  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      buttons.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      const level = btn.dataset.level;
      cards.forEach((card) => {
        card.style.display =
          level === "all" || card.dataset.level === level ? "" : "none";
      });
    });
  });
}
