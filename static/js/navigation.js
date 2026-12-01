(() => {
  const nav = document.querySelector('.site-nav');
  if (!nav) return;

  function closeExcept(target) {
    nav.querySelectorAll('details[open]').forEach(group => {
      if (!group.contains(target)) group.open = false;
    });
  }

  document.addEventListener('click', event => closeExcept(event.target));
  document.addEventListener('focusin', event => closeExcept(event.target));
  nav.addEventListener('keydown', event => {
    const openGroup = event.target.closest('details[open]');
    if (event.key !== 'Escape' || !openGroup) return;
    openGroup.open = false;
    openGroup.querySelector('summary').focus();
  });
})();
