(() => {
  const viewer = document.querySelector('.photo-viewer');
  if (!viewer || typeof viewer.showModal !== 'function') return;

  const image = viewer.querySelector('[data-full-image]');
  const caption = viewer.querySelector('[data-caption]');
  const position = viewer.querySelector('[data-position]');
  let photos = [];
  let current = 0;
  let opener;

  function showPhoto(index) {
    current = (index + photos.length) % photos.length;
    const link = photos[current];
    image.alt = link.querySelector('img').alt;
    image.src = link.href;
    caption.textContent = link.closest('figure').querySelector('figcaption').textContent;
    position.textContent = `Photo ${current + 1} of ${photos.length}`;
  }

  document.querySelectorAll('[data-photo-collection]').forEach(collection => {
    collection.addEventListener('click', event => {
      const link = event.target.closest('a[data-photo]');
      if (!link || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = link;
      photos = Array.from(collection.querySelectorAll('a[data-photo]'));
      showPhoto(photos.indexOf(link));
      viewer.showModal();
    });
  });

  viewer.querySelector('[data-close]').addEventListener('click', () => viewer.close());
  viewer.querySelectorAll('[data-step]').forEach(button => {
    button.addEventListener('click', () => showPhoto(current + Number(button.dataset.step)));
  });
  viewer.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    showPhoto(current + (event.key === 'ArrowRight' ? 1 : -1));
  });
  viewer.addEventListener('close', () => {
    image.removeAttribute('src');
    opener?.focus({ preventScroll: true });
  });
})();
