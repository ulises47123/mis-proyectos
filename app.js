// Mejora opcional: las cuerdas suenan al tocar y las secciones aparecen al bajar.
(() => {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  const sonar = (el) => {
    el.classList.remove("suena");
    void el.offsetWidth; // reinicia la animación
    el.classList.add("suena");
  };

  document.addEventListener("pointerdown", (e) => {
    const bloque = e.target.closest(".destacado, .grupo");
    if (bloque) sonar(bloque);
  }, { passive: true });
  document.addEventListener("focusin", (e) => {
    const bloque = e.target.closest(".destacado, .grupo");
    if (bloque) {
      bloque.classList.remove("espera");
      if (!bloque.contains(e.relatedTarget)) sonar(bloque);
    }
  });

  if (!("IntersectionObserver" in window)) return;
  const ojo = new IntersectionObserver((entradas) => {
    for (const { isIntersecting, target } of entradas) {
      if (!isIntersecting) continue;
      target.classList.remove("espera");
      sonar(target);
      ojo.unobserve(target);
    }
  }, { rootMargin: "0px 0px -8% 0px" });

  for (const bloque of document.querySelectorAll(".destacado, .grupo")) {
    // solo se esconde lo que todavía está fuera de la pantalla
    if (bloque.getBoundingClientRect().top > innerHeight) bloque.classList.add("espera");
    ojo.observe(bloque);
  }
})();
