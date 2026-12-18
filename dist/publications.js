(() => {
  'use strict';
  const en = document.documentElement.lang === 'en';
  const filters = [...document.querySelectorAll('[data-publication-filter]')];
  const items = [...document.querySelectorAll('[data-publication-kind]')];
  if (filters.length) {
    const resultCount = document.querySelector('.pub-result-count');
    function choose(kind, updateUrl = false) {
      if (!['all', 'brandchart', 'insight'].includes(kind)) kind = 'all';
      filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.publicationFilter === kind)));
      let shown = 0;
      items.forEach(item => {
        item.hidden = kind !== 'all' && item.dataset.publicationKind !== kind;
        if (!item.hidden) shown++;
      });
      resultCount.textContent = en ? `${shown} report${shown === 1 ? '' : 's'}` : `${shown}개의 리포트`;
      if (updateUrl) {
        const url = new URL(window.location.href);
        if (kind === 'all') url.searchParams.delete('type');
        else url.searchParams.set('type', kind);
        history.replaceState(null, '', url);
      }
    }
    filters.forEach(button => button.addEventListener('click', () => choose(button.dataset.publicationFilter, true)));
    choose(new URLSearchParams(window.location.search).get('type') || 'all');
  }

  const contents = document.querySelector('.report-contents');
  const expand = document.querySelector('.report-expand');
  if (contents && expand) {
    contents.classList.add('is-collapsed');
    expand.hidden = false;
    expand.addEventListener('click', () => {
      const expanded = expand.getAttribute('aria-expanded') !== 'true';
      expand.setAttribute('aria-expanded', String(expanded));
      contents.classList.toggle('is-collapsed', !expanded);
      expand.textContent = en ? (expanded ? 'Show fewer questions' : 'See all 24 questions') : (expanded ? '질문 목록 접기' : '24개 질문 모두 보기');
    });
  }
})();
