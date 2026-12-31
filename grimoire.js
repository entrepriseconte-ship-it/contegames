(() => {
  const section = document.querySelector('#projets');
  const search = section.querySelector('input[type=search]');
  const filters = section.querySelector('.filters');
  const output = section.querySelector('output');
  const locale = document.documentElement.lang;
  const format = new Intl.NumberFormat(locale);
  const normalize = value => value.toLocaleLowerCase(locale).normalize('NFD')
    .replace(/(\p{Script=Latin})\p{M}+/gu, '$1').replace(/\s+/g, ' ').trim();

  const games = Array.from(section.querySelectorAll('article'), card => {
    const content = card.querySelector('.project-content');
    const words = Array.from(content.querySelectorAll('h3, p'), node => {
      const copy = node.cloneNode(true);
      for (const br of copy.querySelectorAll('br')) br.replaceWith(' ');
      return copy.textContent;
    });
    words.push(content.querySelector('img').alt);
    return {card, tags: content.dataset.tags.split(' '), text: normalize(words.join(' '))};
  });

  function update(active = filters.querySelector('[aria-pressed=true]')) {
    const filter = active.dataset.filter;
    for (const button of filters.children) {
      button.setAttribute('aria-pressed', String(button === active));
    }
    const query = normalize(search.value);
    let count = 0;
    for (const {card, tags, text} of games) {
      card.hidden = (filter !== 'all' && !tags.includes(filter)) || !text.includes(query);
      if (!card.hidden) count++;
    }
    output.textContent = format.format(count) + ' / ' + format.format(games.length);
  }

  search.addEventListener('input', () => update());
  filters.addEventListener('click', event => {
    const button = event.target.closest('button');
    if (button) update(button);
  });
  // Un renvoi d'une autre vitrine doit rester utilisable, même après filtrage.
  document.querySelector('#genres').addEventListener('click', event => {
    if (event.target.closest('a[href^="#jeu-"]')) {
      search.value = '';
      update(filters.firstElementChild);
    }
  });
  search.parentElement.hidden = filters.hidden = output.hidden = false;
  update();
})();
