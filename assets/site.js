const cards = document.querySelectorAll('.info-card');

if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
  cards.forEach((card) => {
    card.addEventListener('pointermove', (event) => {
      const bounds = card.getBoundingClientRect();
      card.style.setProperty('--x', `${event.clientX - bounds.left}px`);
      card.style.setProperty('--y', `${event.clientY - bounds.top}px`);
    }, { passive: true });
  });
}
