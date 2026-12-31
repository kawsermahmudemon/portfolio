document.addEventListener('DOMContentLoaded', () => {
  const cards = document.querySelectorAll('.cert-card');
  if (!cards.length) return;

  // Topic filter: applies to the featured row and the grid together
  const filters = document.querySelectorAll('.cert-filter');
  filters.forEach(btn => btn.addEventListener('click', () => {
    filters.forEach(b => {
      b.classList.toggle('active', b === btn);
      b.setAttribute('aria-pressed', String(b === btn));
    });
    const topic = btn.dataset.filter;
    document.querySelectorAll('#eca-grid .cert-card, .cert-featured .cert-card').forEach(card => {
      card.hidden = topic !== 'all' && card.dataset.cat !== topic;
    });
  }));

  document.body.insertAdjacentHTML('beforeend', `
    <div class="cert-modal-overlay" id="cert-modal" role="dialog" aria-modal="true" aria-labelledby="cert-modal-title">
      <div class="cert-modal-container">
        <div class="cert-preview-content"></div>
        <div class="cert-modal-details">
          <h3 class="cert-detail-title" id="cert-modal-title"></h3>
          <p class="cert-detail-org"></p>
          <p class="cert-detail-date"></p>
          <p class="cert-detail-about"></p>
          <a class="cert-modal-link" target="_blank" rel="noopener noreferrer">Open original file</a>
        </div>
        <button type="button" class="cert-modal-close" aria-label="Close">&times;</button>
      </div>
    </div>`);

  const modal = document.getElementById('cert-modal');
  const box = modal.querySelector('.cert-modal-container');
  const preview = modal.querySelector('.cert-preview-content');
  const link = modal.querySelector('.cert-modal-link');
  const closeBtn = modal.querySelector('.cert-modal-close');
  let opener = null;

  const setText = (selector, text) => {
    const el = modal.querySelector(selector);
    el.textContent = text || '';
    el.hidden = !text;
  };

  const open = card => {
    const d = card.dataset;
    opener = card;
    setText('.cert-detail-title', d.title);
    setText('.cert-detail-org', d.org);
    setText('.cert-detail-date', d.date);
    setText('.cert-detail-about', d.about);
    preview.innerHTML = '';
    if (d.view) {
      const img = new Image();
      img.src = d.view;
      img.alt = d.title + ' certificate';
      preview.appendChild(img);
      link.href = d.file;
    }
    link.style.display = d.view ? '' : 'none';
    box.classList.toggle('no-scan', !d.view);
    modal.classList.add('active');
    document.body.style.overflow = 'hidden';
    closeBtn.focus();
  };

  const close = () => {
    modal.classList.remove('active');
    document.body.style.overflow = '';
    if (opener) opener.focus();
  };

  cards.forEach(card => card.addEventListener('click', () => open(card)));
  closeBtn.addEventListener('click', close);
  modal.addEventListener('click', e => { if (e.target === modal) close(); });
  document.addEventListener('keydown', e => {
    if (!modal.classList.contains('active')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'Tab') {
      const stops = [link, closeBtn].filter(el => el.offsetParent !== null);
      e.preventDefault();
      stops[(stops.indexOf(document.activeElement) + 1) % stops.length].focus();
    }
  });
});
