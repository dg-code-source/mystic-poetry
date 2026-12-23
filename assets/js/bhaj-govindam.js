/**
 * Bhaja Govindam (Moha Mudgara) — Standalone Reader Interactions
 * Reuses the Mystic Poetry Archive theme key ('mystic_theme').
 */

(function () {
  'use strict';

  const mainEl = document.getElementById('bg-main');
  const themeBtn = document.getElementById('theme-toggle-btn');
  const themeIcon = document.getElementById('theme-icon');
  const themeColorMeta = document.getElementById('theme-color-meta');
  const fontDecBtn = document.getElementById('font-decrease');
  const fontIncBtn = document.getElementById('font-increase');
  const copyAllBtn = document.getElementById('copy-all-btn');
  const printBtn = document.getElementById('print-page-btn');
  const searchInput = document.getElementById('bg-search-input');
  const searchStatus = document.getElementById('bg-search-status');
  const emptyState = document.getElementById('bg-empty-state');
  const backToTopBtn = document.getElementById('back-to-top-btn');
  const toastEl = document.getElementById('toast-notification');
  const toastMsg = document.getElementById('toast-message');

  const viewTabs = Array.from(document.querySelectorAll('.view-tab[data-view]'));
  const filterBtns = Array.from(document.querySelectorAll('.bg-filter-btn[data-section]'));
  const verseCards = Array.from(document.querySelectorAll('.bg-verse-card'));
  const sectionHeadings = Array.from(document.querySelectorAll('.bg-section-heading'));
  const copyVerseBtns = Array.from(document.querySelectorAll('.bg-copy-verse-btn'));

  let currentTheme = localStorage.getItem('mystic_theme') || 'dark';
  let currentSection = 'all';
  let fontScale = 1.0;
  let toastTimer = null;

  function applyTheme(theme) {
    currentTheme = theme;
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('mystic_theme', theme);

    if (themeColorMeta) {
      themeColorMeta.setAttribute('content', theme === 'dark' ? '#070a12' : '#faf7ef');
    }

    if (themeIcon) {
      themeIcon.innerHTML = theme === 'dark'
        ? '<path d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
        : '<path d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" fill="currentColor"/>';
    }
  }

  function showToast(message) {
    if (!toastEl || !toastMsg) return;
    toastMsg.textContent = message;
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toastEl.classList.remove('show');
    }, 2600);
  }

  function getText(parent, selector) {
    const node = parent.querySelector(selector);
    return node ? node.textContent.replace(/\s+/g, ' ').trim() : '';
  }

  function getMultilineText(parent, selector) {
    const node = parent.querySelector(selector);
    if (!node) return '';
    return node.innerHTML
      .replace(/<br\s*\/?>/gi, '\n')
      .replace(/<[^>]+>/g, '')
      .replace(/\r/g, '')
      .split('\n')
      .map(line => line.trim())
      .filter(Boolean)
      .join('\n');
  }

  function formatVerseForCopy(card) {
    const num = card.dataset.verse;
    const theme = getText(card, '.bg-verse-theme');
    const sanskrit = getMultilineText(card, '.bg-sanskrit');
    const iast = getMultilineText(card, '.bg-iast');
    const hi = getText(card, '.bg-meaning-hi p');
    const en = getText(card, '.bg-meaning-en p');
    return [
      `श्लोक ${num}${theme ? ` — ${theme}` : ''}`,
      sanskrit,
      iast,
      hi ? `हिन्दी अर्थ: ${hi}` : '',
      en ? `English: ${en}` : ''
    ].filter(Boolean).join('\n');
  }

  function copyText(text, successMsg) {
    if (!navigator.clipboard || !navigator.clipboard.writeText) {
      showToast('क्लिपबोर्ड उपलब्ध नहीं है');
      return;
    }
    navigator.clipboard.writeText(text).then(() => {
      showToast(successMsg);
    }).catch(() => {
      showToast('कॉपी करने में त्रुटि हुई');
    });
  }

  function applyFilters() {
    const query = (searchInput ? searchInput.value : '').trim().toLowerCase();
    let visibleCount = 0;

    verseCards.forEach(card => {
      const matchesSection = currentSection === 'all' || card.dataset.section === currentSection;
      const matchesQuery = !query || card.textContent.toLowerCase().includes(query);
      const show = matchesSection && matchesQuery;
      card.classList.toggle('is-hidden', !show);
      if (show) visibleCount += 1;
    });

    sectionHeadings.forEach(heading => {
      const sec = heading.dataset.section;
      const hasVisible = verseCards.some(
        card => card.dataset.section === sec && !card.classList.contains('is-hidden')
      );
      heading.style.display = hasVisible ? 'flex' : 'none';
    });

    if (searchStatus) {
      searchStatus.textContent = query || currentSection !== 'all'
        ? `${visibleCount} / ${verseCards.length} श्लोक प्रदर्शित`
        : `सम्पूर्ण ${verseCards.length} श्लोक`;
    }

    if (emptyState) {
      emptyState.classList.toggle('show', visibleCount === 0);
    }
  }

  applyTheme(currentTheme);

  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      applyTheme(currentTheme === 'dark' ? 'light' : 'dark');
    });
  }

  viewTabs.forEach(tab => {
    tab.addEventListener('click', () => {
      viewTabs.forEach(t => {
        t.classList.remove('active');
        t.setAttribute('aria-pressed', 'false');
      });
      tab.classList.add('active');
      tab.setAttribute('aria-pressed', 'true');
      if (mainEl) {
        mainEl.setAttribute('data-view', tab.dataset.view);
      }
    });
  });

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => {
        b.classList.remove('active');
        b.setAttribute('aria-pressed', 'false');
      });
      btn.classList.add('active');
      btn.setAttribute('aria-pressed', 'true');
      currentSection = btn.dataset.section;
      applyFilters();
    });
  });

  if (searchInput) {
    searchInput.addEventListener('input', applyFilters);
    window.addEventListener('keydown', (e) => {
      if (e.key === '/' && document.activeElement !== searchInput) {
        e.preventDefault();
        searchInput.focus();
      }
    });
  }

  if (fontIncBtn) {
    fontIncBtn.addEventListener('click', () => {
      if (fontScale < 1.35) {
        fontScale = Math.round((fontScale + 0.08) * 100) / 100;
        document.documentElement.style.setProperty('--reader-font-scale', fontScale);
      }
    });
  }

  if (fontDecBtn) {
    fontDecBtn.addEventListener('click', () => {
      if (fontScale > 0.8) {
        fontScale = Math.round((fontScale - 0.08) * 100) / 100;
        document.documentElement.style.setProperty('--reader-font-scale', fontScale);
      }
    });
  }

  copyVerseBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const card = btn.closest('.bg-verse-card');
      if (!card) return;
      copyText(
        `${formatVerseForCopy(card)}\n\nस्रोत: रहस्यवादी काव्य महाकोश (भज गोविन्दम्)`,
        `श्लोक ${card.dataset.verse} कॉपी हो गया!`
      );
    });
  });

  if (copyAllBtn) {
    copyAllBtn.addEventListener('click', () => {
      const body = verseCards.map(formatVerseForCopy).join('\n\n---\n\n');
      const fullText = [
        '【भज गोविन्दम् (मोहमुद्गरः)】',
        'रचयिता: आदि शंकराचार्य एवं शिष्यगण (सम्पूर्ण 33 श्लोक)',
        '',
        body,
        '',
        '॥ इति श्रीमच्छङ्करभगवतः कृतौ भजगोविन्दं (मोहमुद्गरः) सम्पूर्णम् ॥',
        'स्रोत: रहस्यवादी काव्य महाकोश (https://dg-code-source.github.io/mystic-poetry/bhaj-govindam.html)'
      ].join('\n');
      copyText(fullText, 'सम्पूर्ण 33 श्लोक कॉपी हो गए!');
    });
  }

  if (printBtn) {
    printBtn.addEventListener('click', () => {
      window.print();
    });
  }

  if (backToTopBtn) {
    const updateBackToTop = () => {
      backToTopBtn.classList.toggle('show', window.scrollY > 500);
    };
    window.addEventListener('scroll', updateBackToTop, { passive: true });
    updateBackToTop();
    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  applyFilters();
})();
