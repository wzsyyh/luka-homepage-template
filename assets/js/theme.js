// Theme toggle shared by every page. The initial theme is applied by a tiny
// inline script in <head> so the page never flashes the wrong colors.
(function() {
  const root = document.documentElement;
  const themeToggle = document.getElementById('themeToggle');
  const icon = themeToggle.querySelector('i');

  function setTheme(isDark) {
    root.setAttribute('data-theme', isDark ? 'dark' : 'light');
    icon.classList.toggle('fa-sun', isDark);
    icon.classList.toggle('fa-moon', !isDark);
  }

  setTheme(root.getAttribute('data-theme') === 'dark');

  themeToggle.addEventListener('click', () => {
    const isDark = root.getAttribute('data-theme') !== 'dark';
    setTheme(isDark);
    try { localStorage.setItem('theme', isDark ? 'dark' : 'light'); } catch (e) {}
  });

  // Listen for system theme changes if no saved preference
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
    let saved = null;
    try { saved = localStorage.getItem('theme'); } catch (err) {}
    if (!saved) {
      setTheme(e.matches);
    }
  });
})();
