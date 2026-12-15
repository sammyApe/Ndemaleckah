{
  const menuButton = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  const header = document.querySelector('.site-head');

  const setMenu = (open, returnFocus = false) => {
    if (!menuButton || !nav) return;
    nav.classList.toggle('open', open);
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    const label = menuButton.querySelector('span');
    if (label) label.textContent = open ? 'Close' : 'Menu';
    if (returnFocus) menuButton.focus();
  };

  if (menuButton && nav) {
    menuButton.addEventListener('click', () => {
      setMenu(menuButton.getAttribute('aria-expanded') !== 'true');
    });

    nav.addEventListener('click', event => {
      if (event.target.closest('a')) setMenu(false);
    });

    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
        setMenu(false, true);
      }
    });

    document.addEventListener('click', event => {
      if (header && !header.contains(event.target)) setMenu(false);
    });

    window.matchMedia('(min-width: 1024px)').addEventListener('change', event => {
      if (event.matches) setMenu(false);
    });
  }

  document.querySelectorAll('[data-copy]').forEach(button => {
    const originalLabel = button.textContent;
    let resetTimer;
    button.setAttribute('aria-live', 'polite');

    const fallbackCopy = text => {
      const field = document.createElement('textarea');
      field.value = text;
      field.setAttribute('readonly', '');
      field.style.position = 'fixed';
      field.style.opacity = '0';
      document.body.appendChild(field);
      field.select();
      const copied = document.execCommand('copy');
      field.remove();
      if (!copied) throw new Error('Copy command was unavailable');
    };

    button.addEventListener('click', async () => {
      window.clearTimeout(resetTimer);
      try {
        try {
          await navigator.clipboard.writeText(button.dataset.copy);
        } catch {
          fallbackCopy(button.dataset.copy);
        }
        button.textContent = 'Copied';
        button.classList.add('copied');
      } catch {
        button.textContent = 'Copy failed';
        button.classList.remove('copied');
      }
      resetTimer = window.setTimeout(() => {
        button.textContent = originalLabel;
        button.classList.remove('copied');
      }, 1800);
    });
  });
}
