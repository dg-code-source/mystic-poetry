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
  const wordPopover = document.getElementById('word-popover');
  const wpDev = document.getElementById('wp-dev');
  const wpClose = document.getElementById('wp-close');
  const wpRoman = document.getElementById('wp-roman');
  const wpSplit = document.getElementById('wp-split');
  const wpHiRow = document.getElementById('wp-hi-row');
  const wpHi = document.getElementById('wp-hi');
  const wpEnRow = document.getElementById('wp-en-row');
  const wpEn = document.getElementById('wp-en');
  const wpFreq = document.getElementById('wp-freq');
  const shortcutsHelpBtn = document.getElementById('shortcuts-help-btn');
  const shortcutsDialog = document.getElementById('shortcuts-dialog');
  const shortcutsCloseBtn = document.getElementById('shortcuts-close-btn');

  const glossary = window.BHAJA_GOVINDAM_GLOSSARY || {};
  const PUNCT_EDGE_RE = /^([।॥,.;:!?"'“”‘’()[\]{}–—\-]*)(.*?)([।॥,.;:!?"'“”‘’()[\]{}–—\-]*)$/;
  const PUNCT_TRIM_RE = /^[।॥,.;:!?"'“”‘’()[\]{}–—\-]+|[।॥,.;:!?"'“”‘’()[\]{}–—\-]+$/g;
  const HAS_DEVA_RE = /[\u0900-\u097F]/;
  const DIGITS_ONLY_RE = /^[०-९0-9]+$/;

  let activeWordEl = null;
  const tokenCounts = new Map();

  const viewTabs = Array.from(document.querySelectorAll('.view-tab[data-view]'));
  const filterBtns = Array.from(document.querySelectorAll('.bg-filter-btn[data-section]'));
  const verseCards = Array.from(document.querySelectorAll('.bg-verse-card'));
  const sectionHeadings = Array.from(document.querySelectorAll('.bg-section-heading'));
  const copyVerseBtns = Array.from(document.querySelectorAll('.bg-copy-verse-btn'));

  let currentTheme = localStorage.getItem('mystic_theme') || 'dark';
  let currentSection = 'all';
  let fontScale = 1.0;
  let toastTimer = null;
  let shortcutsReturnFocus = null;
  let popoverReturnFocus = null;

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

  function prefersReducedMotion() {
    try {
      return Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    } catch (_) {
      return false;
    }
  }

  function smoothBehavior() {
    return prefersReducedMotion() ? 'auto' : 'smooth';
  }

  function isEditableTarget(target) {
    if (!target) return false;
    const tag = target.tagName ? target.tagName.toLowerCase() : '';
    return tag === 'input' || tag === 'textarea' || tag === 'select' || Boolean(target.isContentEditable);
  }

  function focusElement(node) {
    if (!node || typeof node.focus !== 'function') return;
    try { node.focus({ preventScroll: true }); } catch (_) {
      try { node.focus(); } catch (__) { /* ignore */ }
    }
  }

  function getFocusable(container) {
    if (!container || typeof container.querySelectorAll !== 'function') return [];
    try {
      return Array.from(container.querySelectorAll(
        'a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
      )).filter(node => {
        if (!node || node.hidden) return false;
        if (typeof node.closest === 'function' && node.closest('[hidden]')) return false;
        if (typeof node.getClientRects === 'function') {
          try { return node.getClientRects().length > 0; } catch (_) { /* fall through */ }
        }
        return true;
      });
    } catch (_) {
      return [];
    }
  }

  function trapFocus(container, event) {
    const focusable = getFocusable(container);
    if (!focusable.length) return;
    const first = focusable[0];
    const last = focusable[focusable.length - 1];
    const active = document.activeElement;
    const inside = Boolean(container && active && (
      active === container || (typeof container.contains === 'function' && container.contains(active))
    ));
    if (event.shiftKey && (active === first || !inside)) {
      event.preventDefault();
      focusElement(last);
    } else if (!event.shiftKey && (active === last || !inside)) {
      event.preventDefault();
      focusElement(first);
    }
  }

  function isShortcutsDialogOpen() {
    return Boolean(shortcutsDialog && !shortcutsDialog.hidden);
  }

  function isWordPopoverOpen() {
    return Boolean(wordPopover && !wordPopover.hidden);
  }

  function openShortcutsDialog() {
    if (!shortcutsDialog) return;
    shortcutsReturnFocus = document.activeElement || shortcutsHelpBtn || null;
    shortcutsDialog.hidden = false;
    if (shortcutsHelpBtn) shortcutsHelpBtn.setAttribute('aria-expanded', 'true');
    focusElement(shortcutsCloseBtn || getFocusable(shortcutsDialog)[0]);
  }

  function closeShortcutsDialog() {
    if (!shortcutsDialog || shortcutsDialog.hidden) return;
    shortcutsDialog.hidden = true;
    if (shortcutsHelpBtn) shortcutsHelpBtn.setAttribute('aria-expanded', 'false');
    focusElement(shortcutsReturnFocus || shortcutsHelpBtn);
    shortcutsReturnFocus = null;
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

  if (shortcutsHelpBtn) {
    shortcutsHelpBtn.addEventListener('click', () => {
      if (isShortcutsDialogOpen()) closeShortcutsDialog();
      else openShortcutsDialog();
    });
  }
  if (shortcutsCloseBtn) shortcutsCloseBtn.addEventListener('click', closeShortcutsDialog);
  if (shortcutsDialog) {
    shortcutsDialog.addEventListener('click', (e) => {
      if (e.target === shortcutsDialog) closeShortcutsDialog();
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
      hideWordPopover();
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
      hideWordPopover();
      applyFilters();
    });
  });

  if (searchInput) {
    searchInput.addEventListener('input', () => {
      hideWordPopover();
      applyFilters();
    });
    window.addEventListener('keydown', (e) => {
      if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey) return;
      if (isShortcutsDialogOpen() || isWordPopoverOpen()) return;
      if (document.activeElement === searchInput || isEditableTarget(document.activeElement)) return;
      e.preventDefault();
      searchInput.focus();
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
      window.scrollTo({ top: 0, behavior: smoothBehavior() });
    });
  }

  function escapeHTML(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#039;');
  }

  function cleanToken(tok) {
    return String(tok || '').replace(PUNCT_TRIM_RE, '').trim();
  }

  function makeInteractiveSanskrit(container, countWords) {
    const rawHtml = container.innerHTML;
    const lines = rawHtml.split(/<br\s*\/?>/i);
    const wrappedLines = lines.map(line => {
      const tmp = document.createElement('div');
      tmp.innerHTML = line;
      const text = tmp.textContent || '';
      return text.split(/(\s+)/).map(part => {
        if (!part || /^\s+$/.test(part)) return part;
        const m = part.match(PUNCT_EDGE_RE);
        const lead = m ? m[1] : '';
        const core = m ? m[2] : part;
        const trail = m ? m[3] : '';
        if (!core || DIGITS_ONLY_RE.test(core) || !HAS_DEVA_RE.test(core)) {
          return escapeHTML(part);
        }
        const key = cleanToken(core);
        if (countWords && key) {
          tokenCounts.set(key, (tokenCounts.get(key) || 0) + 1);
        }
        if (!glossary[key]) {
          return escapeHTML(part);
        }
        return `${escapeHTML(lead)}<span class="g-word" role="button" tabindex="0" data-word="${escapeHTML(key)}">${escapeHTML(core)}</span>${escapeHTML(trail)}`;
      }).join('');
    });
    container.innerHTML = wrappedLines.join('<br>');
  }

  function hideWordPopover(options) {
    const wasOpen = isWordPopoverOpen();
    const focusInside = Boolean(wasOpen && wordPopover && document.activeElement && (
      document.activeElement === wordPopover ||
      (typeof wordPopover.contains === 'function' && wordPopover.contains(document.activeElement))
    ));
    const restoreTarget = activeWordEl || popoverReturnFocus;
    if (wordPopover) wordPopover.hidden = true;
    if (activeWordEl) {
      activeWordEl.classList.remove('active-word');
      activeWordEl = null;
    }
    popoverReturnFocus = null;
    if (wasOpen && focusInside && (!options || options.restoreFocus !== false)) {
      focusElement(restoreTarget);
    }
  }

  function showWordPopover(anchorEl) {
    if (!wordPopover || !anchorEl) return;
    if (activeWordEl === anchorEl && isWordPopoverOpen()) {
      hideWordPopover();
      return;
    }
    const wasOpen = isWordPopoverOpen();
    if (!wasOpen) popoverReturnFocus = document.activeElement || anchorEl;
    const word = anchorEl.dataset.word || cleanToken(anchorEl.textContent);
    const row = glossary[word];
    if (!row) return;

    if (activeWordEl) activeWordEl.classList.remove('active-word');
    activeWordEl = anchorEl;
    anchorEl.classList.add('active-word');

    wpDev.textContent = word;
    if (row[0]) {
      wpRoman.textContent = row[0];
      wpRoman.hidden = false;
    } else {
      wpRoman.hidden = true;
    }
    if (row[3]) {
      wpSplit.textContent = `संधि / पदच्छेद: ${row[3]}`;
      wpSplit.hidden = false;
    } else {
      wpSplit.hidden = true;
    }
    wpHiRow.hidden = !row[2];
    wpHi.textContent = row[2] || '';
    wpEnRow.hidden = !row[1];
    wpEn.textContent = row[1] || '';

    const count = tokenCounts.get(word) || 0;
    if (count > 0) {
      wpFreq.textContent = `भज गोविन्दम् के 33 श्लोकों में ${count} बार प्रयुक्त`;
      wpFreq.hidden = false;
    } else {
      wpFreq.hidden = true;
    }

    wordPopover.hidden = false;
    const r = anchorEl.getBoundingClientRect();
    const pw = Math.min(340, window.innerWidth - 24);
    const left = Math.max(12, Math.min(r.left, window.innerWidth - pw - 12));
    const below = r.bottom + 8;
    const ph = wordPopover.offsetHeight || 160;
    const top = below + ph > window.innerHeight - 12 ? Math.max(12, r.top - ph - 8) : below;
    wordPopover.style.left = `${left}px`;
    wordPopover.style.top = `${top}px`;
    focusElement(wpClose || getFocusable(wordPopover)[0]);
  }

  // Convert verse Sanskrit lines and refrain into clickable words
  document.querySelectorAll('.bg-sanskrit').forEach(node => makeInteractiveSanskrit(node, true));
  document.querySelectorAll('.bg-refrain-text').forEach(node => makeInteractiveSanskrit(node, false));

  if (mainEl) {
    mainEl.addEventListener('click', (e) => {
      const wordEl = e.target.closest('.g-word');
      if (wordEl && mainEl.contains(wordEl)) {
        e.stopPropagation();
        showWordPopover(wordEl);
      }
    });
    mainEl.addEventListener('keydown', (e) => {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      const wordEl = e.target.closest('.g-word');
      if (wordEl && mainEl.contains(wordEl)) {
        e.preventDefault();
        showWordPopover(wordEl);
      }
    });
  }

  if (wpClose) {
    wpClose.addEventListener('click', (e) => {
      e.stopPropagation();
      hideWordPopover();
    });
  }

  document.addEventListener('click', (e) => {
    if (!wordPopover || wordPopover.hidden) return;
    if (!wordPopover.contains(e.target) && !e.target.closest('.g-word')) {
      hideWordPopover();
    }
  });

  window.addEventListener('keydown', (e) => {
    if (isShortcutsDialogOpen()) {
      if (e.key === 'Escape') {
        e.preventDefault();
        closeShortcutsDialog();
        return;
      }
      if (e.key === 'Tab') {
        trapFocus(shortcutsDialog, e);
        return;
      }
      return;
    }
    if (isWordPopoverOpen()) {
      if (e.key === 'Escape') {
        e.preventDefault();
        hideWordPopover();
        return;
      }
      if (e.key === 'Tab') {
        trapFocus(wordPopover, e);
        return;
      }
    }
    if (e.key === '?' && !e.ctrlKey && !e.metaKey && !e.altKey && !isEditableTarget(document.activeElement)) {
      e.preventDefault();
      openShortcutsDialog();
    }
  });

  window.addEventListener('resize', hideWordPopover);

  applyFilters();
})();
