/* Runs before the page is drawn, so the saved theme and language show at once. */
(function () {
  var root = document.documentElement, theme, lang;
  try { theme = localStorage.getItem('theme'); lang = localStorage.getItem('lang'); } catch (e) { /* storage is blocked */ }
  if (/[?&]lang=bn\b/.test(location.search)) lang = 'bn';
  root.dataset.theme = theme || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  root.dataset.lang = lang === 'bn' ? 'bn' : 'en';
  root.lang = root.dataset.lang;
  root.classList.add('js');
})();
