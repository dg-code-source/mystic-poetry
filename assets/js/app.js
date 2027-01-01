/**
 * Mystic Poetry Heritage Hub (रहस्यवादी काव्य महाकोश)
 * Multi-Poet Trilingual Master Edition:
 * - Baba Bulleh Shah (351 Masterpieces)
 * - Sant Ravidas Ji (208 Masterpieces)
 * - Baba Sheikh Farid (134 Masterpieces)
 * - Sant Mirabai (418 Masterpieces)
 * - Sant Kabir Das (563 works / 1,746 compositions / 7,752 lines)
 * - Sant Saami (18 chapters / 2,238 verified slokas)
 *
 * Site architecture:
 * - Compact generated catalog (`window.MYSTIC_SITE_CATALOG`) + lazy per-poet
 *   manifests, per-work chunks, and on-demand full-text search indexes; no
 *   eager aggregate corpus scripts.
 * - Route-driven views: hub, search, bookmarks, recent, poet landing, genre
 *   browse, collection TOC, work reader and composition reader.
 * - Legacy hash routes remain supported.
 */

(function () {
  'use strict';

  const catalog = window.MYSTIC_SITE_CATALOG || null;
  const CATALOG_POETS = catalog && Array.isArray(catalog.poets) ? catalog.poets : [];
  const POET_ORDER = CATALOG_POETS.map(p => p.id);
  const POET_META = {};
  CATALOG_POETS.forEach(p => { POET_META[p.id] = p; });

  const POET_THEME_CLASS = {
    'bulleh-shah': 'bulleh-theme',
    'sant-ravidas': 'ravidas-theme',
    'sheikh-farid': 'farid-theme',
    'meerabai': 'meerabai-theme',
    'sant-kabir': 'kabir-theme',
    'saami': 'saami-theme'
  };

  const POET_COLOR = {
    'bulleh-shah': 'var(--gold-primary)',
    'sant-ravidas': 'var(--ravidas-text)',
    'sheikh-farid': 'var(--farid-text)',
    'meerabai': 'var(--meerabai-text)',
    'sant-kabir': 'var(--kabir-text)',
    'saami': 'var(--saami-text)'
  };

  const POET_PILL_CLASS = {
    'bulleh-shah': 'bulleh-pill',
    'sant-ravidas': 'ravidas-pill',
    'sheikh-farid': 'farid-pill',
    'meerabai': 'meerabai-pill',
    'sant-kabir': 'kabir-pill',
    'saami': 'saami-pill'
  };

  const GENRE_ALIASES = {
    pada: 'padaavali',
    doha: 'dohe',
    siharfi: 'siharfian',
    siharfian: 'siharfian',
    siharfiyan: 'siharfian'
  };

  const RECENT_KEY = 'mystic_recent';
  const MAX_RECENT = 20;
  const SIDEBAR_STATE_KEY = 'mystic_sidebar_state';
  const PREF_VIEW_MODE_KEY = 'mystic_view_mode';
  const PREF_FONT_SCALE_KEY = 'mystic_font_scale';
  const PREF_SIDEBAR_COLLAPSED_KEY = 'mystic_sidebar_collapsed';
  const PREF_COMPACT_MODE_KEY = 'mystic_compact_mode';
  const PREF_COLLAPSED_SECTIONS_KEY = 'mystic_collapsed_sections';
  const PREF_READER_SCROLL_KEY = 'mystic_reader_scroll';
  const MAX_READER_SCROLL_ENTRIES = 60;
  const SIDEBAR_BATCH = 30;
  const COLLECTION_BATCH = 30;
  const SIDEBAR_SEARCH_DEBOUNCE = 200;
  const TOC_SEARCH_DEBOUNCE = 200;
  const READER_TOOLBAR_TOP_ZONE = 96;
  const READER_TOOLBAR_HIDE_DELTA = 8;
  const READER_TOOLBAR_REVEAL_DELTA = 6;
  const READER_BOTTOM_BAR_REVEAL_STEPS = 2;
  const READER_UP_SCROLL_GAP_MS = 300;
  const VALID_VIEW_MODES = ['all', 'verses', 'gloss', 'trans'];
  const SEARCH_PAGE_SIZE = 50;
  const SEARCH_SCOPES = ['all', 'original', 'gloss', 'translation', 'commentary'];
  const SEARCH_SCOPE_LABELS = {
    all: 'सम्पूर्ण पाठ',
    original: 'मूल पाठ',
    gloss: 'शब्दार्थ',
    translation: 'अनुवाद',
    commentary: 'भाष्य / टिप्पणी'
  };
  const SEARCH_FIELD_LABELS = {
    original: 'मूल पाठ',
    gloss: 'शब्दार्थ',
    translation: 'अनुवाद',
    commentary: 'भाष्य / टिप्पणी'
  };
  const SEARCH_FIELD_ORDER = ['original', 'gloss', 'translation', 'commentary'];
  const SEARCH_FIELD_RANK = { original: 20, gloss: 30, translation: 40, commentary: 50 };

  const SCOPE_LABELS = {
    canonical_core: 'मुख्य संकलन',
    parishisht_unique: 'पद परिशिष्ट',
    supplemental_sggs_appendix: 'परिशिष्ट सलोक',
    supplemental_popular: 'लोकप्रिय पूरक'
  };

  const READER_SECTION_META = {
    'section-original-text': { label: '📜 मूल पाठ', navId: 'reader-nav-original', toggleId: 'section-toggle-original' },
    'section-gloss-text': { label: '🔍 शब्दार्थ', navId: 'reader-nav-gloss', toggleId: 'section-toggle-gloss' },
    'section-translations': { label: '✍️ काव्यानुवाद', navId: 'reader-nav-trans', toggleId: 'section-toggle-translations' },
    'section-commentary': { label: '🕊️ भावार्थ', navId: 'reader-nav-commentary', toggleId: 'section-toggle-commentary' },
    'section-notes': { label: '📝 टिप्पणियाँ', navId: 'reader-nav-notes', toggleId: null },
    'section-variants': { label: '🔀 पाठांतर', navId: 'reader-nav-variants', toggleId: null }
  };
  const READER_SECTION_ORDER = Object.keys(READER_SECTION_META);

  function readRecent() {
    try {
      const raw = JSON.parse(localStorage.getItem(RECENT_KEY) || '[]');
      return Array.isArray(raw) ? raw.filter(r => r && typeof r === 'object' && r.poetId && r.uid).slice(0, MAX_RECENT) : [];
    } catch (_) {
      return [];
    }
  }

  function readStoredString(key, fallback) {
    try {
      const value = localStorage.getItem(key);
      return value === null || value === undefined ? fallback : value;
    } catch (_) {
      return fallback;
    }
  }

  function readStoredNumber(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      if (raw === null || raw === undefined || raw === '') return fallback;
      const parsed = parseFloat(raw);
      return Number.isFinite(parsed) ? parsed : fallback;
    } catch (_) {
      return fallback;
    }
  }

  function readSidebarStateMap() {
    try {
      const raw = JSON.parse(localStorage.getItem(SIDEBAR_STATE_KEY) || '{}');
      return raw && typeof raw === 'object' && !Array.isArray(raw) ? raw : {};
    } catch (_) {
      return {};
    }
  }

  function persistSidebarStateMap() {
    try {
      localStorage.setItem(SIDEBAR_STATE_KEY, JSON.stringify(state.sidebarStateMap || {}));
    } catch (_) { /* storage unavailable */ }
  }

  function getSavedSidebarState(key) {
    if (!key) return null;
    const map = state.sidebarStateMap || {};
    const entry = map[key];
    return entry && typeof entry === 'object' ? entry : null;
  }

  function readCollapsedSections() {
    try {
      const raw = JSON.parse(localStorage.getItem(PREF_COLLAPSED_SECTIONS_KEY) || '{}');
      if (!raw || typeof raw !== 'object' || Array.isArray(raw)) return {};
      const out = {};
      Object.keys(raw).forEach(id => {
        if (READER_SECTION_META[id] && raw[id]) out[id] = true;
      });
      return out;
    } catch (_) {
      return {};
    }
  }

  function persistCollapsedSections() {
    try {
      localStorage.setItem(PREF_COLLAPSED_SECTIONS_KEY, JSON.stringify(state.collapsedSections || {}));
    } catch (_) { /* storage unavailable */ }
  }

  function readReaderScrollMap() {
    try {
      const raw = JSON.parse(localStorage.getItem(PREF_READER_SCROLL_KEY) || '{}');
      if (!raw || typeof raw !== 'object' || Array.isArray(raw)) return {};
      const out = {};
      Object.keys(raw).forEach(key => {
        const value = Number(raw[key]);
        if (Number.isFinite(value) && value >= 0) out[key] = Math.round(value);
      });
      return out;
    } catch (_) {
      return {};
    }
  }

  function persistReaderScrollMap() {
    try {
      localStorage.setItem(PREF_READER_SCROLL_KEY, JSON.stringify(state.readerScrollMap || {}));
    } catch (_) { /* storage unavailable */ }
  }

  function buildInitialPoets() {
    const out = {};
    CATALOG_POETS.forEach(meta => {
      const genres = Array.isArray(meta.genres) ? meta.genres : [];
      const tabs = [{ id: 'all', label: `सभी (${meta.total_works})` }];
      genres.forEach(g => {
        tabs.push({ id: g.id, label: `${g.label} (${g.count})` });
      });
      tabs.push({ id: 'bookmarks', label: '★ पसंदीदा' });
      out[meta.id] = {
        id: meta.id,
        name: meta.name,
        name_en: meta.name_en,
        emblem: meta.emblem,
        total: meta.total_works,
        color: POET_COLOR[meta.id] || 'var(--gold-primary)',
        meta,
        manifest: null,
        manifestLoaded: false,
        manifestIndex: null,
        manifestShardCache: {},
        manifestLoadedShardIds: new Set(),
        data: {},
        tabs
      };
    });
    return out;
  }

  // Application State
  const state = {
    currentPoet: null,
    currentUid: null,
    currentWorkItem: null,
    activeCompositionIndex: null,
    currentFilter: 'all',
    currentRouteType: 'hub',
    searchQuery: '',
    searchLimit: SEARCH_PAGE_SIZE,
    searchResults: null,
    searchQueryTerms: [],
    searchIndexes: {},
    searchShardIndexes: {},
    searchShardCache: {},
    searchShardsLoadedByPoet: {},
    stotraSearchIndex: null,
    viewMode: VALID_VIEW_MODES.includes(readStoredString(PREF_VIEW_MODE_KEY, 'all'))
      ? readStoredString(PREF_VIEW_MODE_KEY, 'all')
      : 'all',
    fontScale: Math.max(0.8, Math.min(1.35, readStoredNumber(PREF_FONT_SCALE_KEY, 1.0))),
    sidebarCollapsed: readStoredString(PREF_SIDEBAR_COLLAPSED_KEY, '0') === '1',
    compactMode: readStoredString(PREF_COMPACT_MODE_KEY, '0') === '1',
    collapsedSections: readCollapsedSections(),
    readerScrollMap: readReaderScrollMap(),
    activeReaderSection: 'section-original-text',
    activeReaderLine: null,
    readerHighlightedLineEl: null,
    readerScrollTimer: null,
    readerExtraFlags: { notes: false, variants: false },
    readAllMode: false,
    theme: localStorage.getItem('mystic_theme') || 'dark',
    bookmarks: new Set(JSON.parse(localStorage.getItem('mystic_bookmarks') || '[]')),
    recent: readRecent(),
    currentPoemContext: null,
    currentDisplayData: null,
    poetWordIndex: {},
    activeWordEl: null,
    routeToken: 0,
    poets: buildInitialPoets(),
    loadingPromises: {},
    // Phase 2 directory / navigation state
    poetView: null,
    currentGenreId: null,
    sidebarMode: 'works',
    collectionUid: null,
    sidebarLimit: SIDEBAR_BATCH,
    collectionLimit: COLLECTION_BATCH,
    sidebarSearchTimer: null,
    sidebarScrollTimer: null,
    tocSearchTimer: null,
    jumpHighlightUid: null,
    sidebarStateMap: readSidebarStateMap(),
    routePrev: null,
    mobileDrawerOpen: false,
    lastFocusBeforeDrawer: null,
    pendingSidebarScroll: null,
    lastReaderScrollY: 0,
    readerScrollDirection: null,
    readerUpwardScrolls: 0,
    readerLastScrollAt: 0,
    readerToolbarHidden: false,
    readerBottomBarHidden: false
  };

  let wordPopoverReturnFocus = null;
  let shortcutsReturnFocus = null;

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

  function loadingStatusHtml(message, extraClass) {
    return `<div class="site-loading-state${extraClass ? ' ' + extraClass : ''}" role="status" aria-live="polite" aria-busy="true"><span class="site-loading-spinner" aria-hidden="true"></span><span>${escapeHTML(message)}</span></div>`;
  }

  // DOM Elements
  const el = {
    // Views
    hubView: document.getElementById('hub-view'),
    poetWorkspace: document.getElementById('poet-workspace-view'),
    welcomeView: document.getElementById('welcome-hero-view'),
    poemView: document.getElementById('poem-reader-view'),
    genreBrowseView: document.getElementById('genre-browse-view'),
    libraryPageView: document.getElementById('library-page-view'),
    libraryPageContent: document.getElementById('library-page-content'),

    // Header
    brandHeader: document.getElementById('brand-header-link'),
    headerEmblem: document.getElementById('header-emblem'),
    headerMainTitle: document.getElementById('header-main-title'),
    headerSubTitle: document.getElementById('header-sub-title'),
    headerSearchForm: document.getElementById('header-search-form'),
    hubSearchForm: document.getElementById('hub-search-form'),
    navHubBtn: document.getElementById('nav-hub-btn'),
    poetSwitcherBtn: document.getElementById('poet-switcher-btn'),
    poetSwitcherLabel: document.getElementById('poet-switcher-label'),
    searchInput: document.getElementById('search-input'),
    randomBtn: document.getElementById('random-kafi-btn'),
    bookmarksBtn: document.getElementById('bookmarks-view-btn'),
    themeBtn: document.getElementById('theme-toggle-btn'),
    themeIcon: document.getElementById('theme-icon'),
    sidebarToggleBtn: document.getElementById('sidebar-toggle-btn'),
    sidebar: document.getElementById('app-sidebar'),
    sidebarBackdrop: document.getElementById('sidebar-backdrop'),
    sidebarCloseBtn: document.getElementById('sidebar-close-btn'),
    backToTopBtn: document.getElementById('back-to-top-btn'),
    themeColorMeta: document.getElementById('theme-color-meta'),
    breadcrumbNav: document.getElementById('site-breadcrumb'),

    // Hub specific
    hubSearchInput: document.getElementById('hub-search-input'),
    hubPoetsGrid: document.getElementById('hub-poets-grid'),
    hubStotrasSection: document.getElementById('hub-stotras-section'),
    hubContinueSection: document.getElementById('hub-continue-section'),
    hubFutureGrid: document.getElementById('hub-future-grid'),

    // Sidebar inside poet workspace
    sidebarPoetEmblem: document.getElementById('sidebar-poet-emblem'),
    sidebarPoetName: document.getElementById('sidebar-poet-name'),
    sidebarBackToHub: document.getElementById('sidebar-back-to-hub'),
    sidebarTabsContainer: document.getElementById('sidebar-tabs-container'),
    sidebarSearchInput: document.getElementById('sidebar-search-input'),
    sidebarSearchClear: document.getElementById('sidebar-search-clear'),
    sidebarContextBar: document.getElementById('sidebar-context-bar'),
    sidebarJumpForm: document.getElementById('sidebar-jump-form'),
    sidebarJumpInput: document.getElementById('sidebar-jump-input'),
    sidebarCollapseBtn: document.getElementById('sidebar-collapse-btn'),
    filteredCountBadge: document.getElementById('filtered-count-badge'),
    kafiList: document.getElementById('kafi-list-container'),

    // Poet landing (Phase 2)
    welcomeStatsRow: document.getElementById('welcome-stats-row'),
    welcomeContinueSlot: document.getElementById('welcome-continue-slot'),
    welcomeScopeNotes: document.getElementById('welcome-scope-notes'),
    welcomeFeatured: document.getElementById('welcome-featured'),
    welcomeStartBtn: document.getElementById('welcome-start-btn'),
    welcomeSearchBtn: document.getElementById('welcome-search-btn'),

    // Poem Reader
    poemGenreBadge: document.getElementById('poem-genre-badge'),
    poemRagaBadge: document.getElementById('poem-raga-badge'),
    poemIndexBadge: document.getElementById('poem-index-badge'),
    poemScopeBadge: document.getElementById('poem-scope-badge'),
    poemAttributionBadge: document.getElementById('poem-attribution-badge'),
    poemNotesBadge: document.getElementById('poem-notes-badge'),
    poemVariantsBadge: document.getElementById('poem-variants-badge'),
    poemTitleDev: document.getElementById('poem-title-dev'),
    poemTitleEn: document.getElementById('poem-title-en'),
    poemOriginalContainer: document.getElementById('poem-original-text-container'),
    poemVersesContainer: document.getElementById('poem-verses-container'),
    poemNotesContainer: document.getElementById('poem-notes-container'),
    poemVariantsContainer: document.getElementById('poem-variants-container'),
    poemTransHindi: document.getElementById('poem-trans-hindi'),
    poemTransEnglish: document.getElementById('poem-trans-english'),
    poemCommentary: document.getElementById('poem-commentary-content'),
    prevPoemBtn: document.getElementById('nav-prev-poem-btn'),
    nextPoemBtn: document.getElementById('nav-next-poem-btn'),
    returnHubBtn: document.getElementById('nav-return-hub-btn'),
    backToTocBtn: document.getElementById('nav-back-toc-btn'),
    prevWorkBtn: document.getElementById('nav-prev-work-btn'),
    nextWorkBtn: document.getElementById('nav-next-work-btn'),
    readerWorkNav: document.getElementById('reader-work-nav'),
    copyPoemBtn: document.getElementById('copy-poem-btn'),
    copyLinkBtn: document.getElementById('copy-link-btn'),
    bookmarkToggleBtn: document.getElementById('bookmark-toggle-btn'),
    fontDecBtn: document.getElementById('font-decrease'),
    fontIncBtn: document.getElementById('font-increase'),
    compactModeToggle: document.getElementById('compact-mode-toggle'),
    readerThemeBtn: document.getElementById('reader-theme-btn'),
    readerToolbar: document.getElementById('reader-toolbar'),
    readerProgress: document.getElementById('reader-progress'),
    readerProgressBar: document.getElementById('reader-progress-bar'),
    readerSectionNav: document.getElementById('reader-section-nav'),
    readerSectionSelect: document.getElementById('reader-section-select'),
    readerMobileBar: document.getElementById('reader-mobile-bar'),
    mobileTocBtn: document.getElementById('mobile-toc-btn'),
    mobilePrevBtn: document.getElementById('mobile-prev-btn'),
    mobileNextBtn: document.getElementById('mobile-next-btn'),
    sectionOriginal: document.getElementById('section-original-text'),
    sectionGloss: document.getElementById('section-gloss-text'),
    sectionTranslations: document.getElementById('section-translations'),
    sectionCommentary: document.getElementById('section-commentary'),
    sectionNotes: document.getElementById('section-notes'),
    sectionVariants: document.getElementById('section-variants'),
    sectionToggleBtns: [
      'section-toggle-original',
      'section-toggle-gloss',
      'section-toggle-translations',
      'section-toggle-commentary'
    ].map(id => document.getElementById(id)).filter(Boolean),
    readerNavBtns: [
      'reader-nav-original',
      'reader-nav-gloss',
      'reader-nav-trans',
      'reader-nav-commentary',
      'reader-nav-notes',
      'reader-nav-variants'
    ].map(id => document.getElementById(id)).filter(Boolean),

    // Toast & Word Popover
    toast: document.getElementById('toast-notification'),
    toastMsg: document.getElementById('toast-message'),
    shortcutsHelpBtn: document.getElementById('shortcuts-help-btn'),
    shortcutsDialog: document.getElementById('shortcuts-dialog'),
    shortcutsCloseBtn: document.getElementById('shortcuts-close-btn'),
    wordPopover: document.getElementById('word-popover'),
    wpDev: document.getElementById('wp-dev'),
    wpClose: document.getElementById('wp-close'),
    wpRoman: document.getElementById('wp-roman'),
    wpSplit: document.getElementById('wp-split'),
    wpHiRow: document.getElementById('wp-hi-row'),
    wpHi: document.getElementById('wp-hi'),
    wpEnRow: document.getElementById('wp-en-row'),
    wpEn: document.getElementById('wp-en'),
    wpNote: document.getElementById('wp-note'),
    wpLine: document.getElementById('wp-line'),
    wpLineHi: document.getElementById('wp-line-hi'),
    wpLineEn: document.getElementById('wp-line-en'),
    wpFreq: document.getElementById('wp-freq'),
    viewModeTabs: document.querySelectorAll('.view-tab')
  };

  function applyTheme(theme) {
    state.theme = theme;
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('mystic_theme', theme);

    if (el.themeColorMeta) {
      el.themeColorMeta.setAttribute('content', theme === 'dark' ? '#070a12' : '#faf7ef');
    }

    if (el.themeIcon) {
      el.themeIcon.innerHTML = theme === 'dark'
        ? '<path d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
        : '<path d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" fill="currentColor"/>';
    }

    if (el.readerThemeBtn) {
      el.readerThemeBtn.textContent = theme === 'dark' ? '☀️' : '🌙';
      el.readerThemeBtn.setAttribute('aria-label', theme === 'dark' ? 'लाइट थीम चुनें' : 'डार्क थीम चुनें');
    }
  }

  function toggleTheme() {
    applyTheme(state.theme === 'dark' ? 'light' : 'dark');
  }

  // Toast Notification
  let toastTimer = null;
  let jumpHighlightTimer = null;
  function showToast(message) {
    if (el.toast && el.toastMsg) {
      el.toastMsg.textContent = message;
      el.toast.classList.add('show');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => {
        el.toast.classList.remove('show');
      }, 2600);
    }
  }

  // Route and URL helpers
  function safeDecode(str) {
    try {
      return decodeURIComponent(str);
    } catch (_) {
      return str;
    }
  }

  function parseHash() {
    const raw = window.location.hash || '';
    const withoutHash = raw.replace(/^#/, '');
    const qIndex = withoutHash.indexOf('?');
    const pathPart = qIndex >= 0 ? withoutHash.slice(0, qIndex) : withoutHash;
    const queryPart = qIndex >= 0 ? withoutHash.slice(qIndex + 1) : '';
    const path = pathPart.replace(/^\/+|\/+$/g, '');
    const segs = path ? path.split('/').map(safeDecode) : [];
    return {
      raw,
      path,
      segs,
      params: new URLSearchParams(queryPart)
    };
  }

  function buildSearchHash(q, poet, genre, work, scope) {
    const params = new URLSearchParams();
    if (q) params.set('q', q);
    if (poet) params.set('poet', poet);
    if (genre) params.set('genre', genre);
    if (work) params.set('work', work);
    if (scope && scope !== 'all') params.set('scope', scope);
    const qs = params.toString();
    return `#/search${qs ? `?${qs}` : ''}`;
  }

  function genreAlias(genre) {
    const key = String(genre || '').toLowerCase();
    return GENRE_ALIASES[key] || key;
  }

  function normalizeGenre(genre) {
    return genreAlias(genre);
  }

  function workHash(poetId, item) {
    return `#/${poetId}/${item.genre}-${item.id}`;
  }

  function compositionHash(poetId, item, index) {
    return `#/${poetId}/${item.genre}-${item.id}/${index}`;
  }

  function workReadAllHash(poetId, item) {
    return `#/${poetId}/${item.genre}-${item.id}?view=all`;
  }

  function genreHash(poetId, genreId) {
    return `#/${poetId}/${genreId}/`;
  }

  function isCollectionItem(item) {
    if (!item) return false;
    const toc = Array.isArray(item.composition_toc) ? item.composition_toc : [];
    return toc.length > 1 || Number(item.composition_count || 1) > 1;
  }

  function directoryRefHref(poetId, ref) {
    if (!ref || !ref.genre || !ref.id) return `#/${poetId}/`;
    const base = `#/${poetId}/${ref.genre}-${ref.id}`;
    return ref.comp_index ? `${base}/${ref.comp_index}` : base;
  }

  function recentHref(entry) {
    const poetId = entry.poetId;
    const genre = entry.genre;
    const id = entry.id;
    if (entry.compIndex) {
      return `#/${poetId}/${genre}-${id}/${entry.compIndex}`;
    }
    return `#/${poetId}/${genre}-${id}`;
  }

  function findManifestItem(poetId, genre, id) {
    const poet = state.poets[poetId];
    if (!poet || !Array.isArray(poet.manifest)) return null;
    const wanted = normalizeGenre(genre);
    return poet.manifest.find(item => {
      if (Number(item.id) !== Number(id)) return false;
      const itemGenre = String(item.genre || '').toLowerCase();
      return itemGenre === wanted || genreAlias(itemGenre) === wanted ||
        (itemGenre.startsWith(wanted.slice(0, 4)) && wanted.length >= 4);
    }) || null;
  }

  function getManifestMap(poetId) {
    const poet = state.poets[poetId];
    if (!poet || !Array.isArray(poet.manifest)) return null;
    if (!poet.manifestByUid) {
      poet.manifestByUid = new Map(poet.manifest.map(item => [item.uid, item]));
    }
    return poet.manifestByUid;
  }

  function findManifestItemByUid(poetId, uid) {
    const poet = state.poets[poetId];
    if (!poet || !Array.isArray(poet.manifest)) return null;
    const map = getManifestMap(poetId);
    return (map && map.get(uid)) || null;
  }

  function catalogCountsText() {
    const counts = (catalog && catalog.counts) || {};
    return {
      works: counts.works || 1692,
      poets: counts.poets || CATALOG_POETS.length || 6,
      stotras: counts.stotras || 3,
      compositions: counts.compositions || 0,
      lines: counts.lines || 0
    };
  }

  function updateHeaderForLibrary() {
    const counts = catalogCountsText();
    if (el.headerEmblem) el.headerEmblem.textContent = '✨';
    if (el.headerMainTitle) el.headerMainTitle.textContent = 'रहस्यवादी काव्य महाकोश';
    if (el.headerSubTitle) el.headerSubTitle.textContent = `Mystic Poetry Archive • ${counts.works.toLocaleString('en-US')} Masterpieces`;
    if (el.navHubBtn) el.navHubBtn.style.display = 'inline-flex';
    if (el.poetSwitcherBtn) el.poetSwitcherBtn.style.display = 'none';
    if (el.sidebarToggleBtn) el.sidebarToggleBtn.style.display = 'none';
  }

  function setBreadcrumb(items) {
    if (!el.breadcrumbNav) return;
    if (!items || items.length === 0) {
      el.breadcrumbNav.innerHTML = '';
      el.breadcrumbNav.style.display = 'none';
      return;
    }
    const parts = [`<a class="breadcrumb-link" href="#/">🏛️ महाकोश</a>`];
    items.forEach((item, idx) => {
      parts.push('<span class="breadcrumb-sep" aria-hidden="true">/</span>');
      if (item.href && idx < items.length - 1) {
        parts.push(`<a class="breadcrumb-link" href="${escapeHTML(item.href)}">${escapeHTML(item.label)}</a>`);
      } else {
        parts.push(`<span class="breadcrumb-current" aria-current="page">${escapeHTML(item.label)}</span>`);
      }
    });
    el.breadcrumbNav.innerHTML = `<div class="site-breadcrumb-inner">${parts.join('')}</div>`;
    el.breadcrumbNav.style.display = 'block';
  }

  function renderHubStatic() {
    if (!el.hubPoetsGrid) return;
    el.hubPoetsGrid.innerHTML = CATALOG_POETS.map(meta => {
      const themeClass = POET_THEME_CLASS[meta.id] || 'bulleh-theme';
      const pillClass = POET_PILL_CLASS[meta.id] || 'bulleh-pill';
      const genres = Array.isArray(meta.genres) ? meta.genres : [];
      const totalLabel = meta.composition_total && meta.composition_total > meta.total_works
        ? `${meta.total_works} कार्य • ${meta.composition_total} रचनाएं`
        : `${meta.total_works} रचनाएं`;
      const shownGenres = genres.slice(0, 8);
      const extraCount = genres.length - shownGenres.length;
      const genreChips = shownGenres.map(g => `
        <a class="genre-chip" href="${genreHash(meta.id, g.id)}">
          ${escapeHTML(g.label)} <span class="chip-count">${g.count}</span>
        </a>
      `).join('') + (extraCount > 0 ? `
        <a class="genre-chip genre-chip-more" href="#/${meta.id}/">+${extraCount} और विधाएं →</a>
      ` : '');
      const quote = meta.quote ? `
        <div class="poet-quote-box">
          <div class="poet-quote-text">“${escapeHTML(meta.quote)}”</div>
          ${meta.quote_en ? `<div class="poet-quote-en">“${escapeHTML(meta.quote_en)}”</div>` : ''}
          ${meta.quote_source ? `<div class="poet-quote-source">— ${escapeHTML(meta.quote_source)}</div>` : ''}
        </div>
      ` : '';
      return `
        <article class="poet-card ${themeClass}" id="card-${meta.id}">
          <div>
            <div class="poet-card-header">
              <div class="poet-emblem-large">${escapeHTML(meta.emblem || '')}</div>
              <div class="poet-title-meta">
                <h3>${escapeHTML(meta.name || '')}</h3>
                <div class="poet-en-name">${escapeHTML(meta.name_en || '')}${meta.era ? ` (${escapeHTML(meta.era)})` : ''}</div>
                <div class="poet-badges-row">
                  ${meta.tradition ? `<span class="meta-pill">${escapeHTML(meta.tradition)}</span>` : ''}
                  ${meta.region ? `<span class="meta-pill">${escapeHTML(meta.region)}</span>` : ''}
                  <span class="meta-pill ${pillClass}">${escapeHTML(totalLabel)}</span>
                </div>
              </div>
            </div>
            <p class="poet-card-desc">${escapeHTML(meta.description || '')}</p>
            ${quote}
            <div class="poet-genres-summary">
              <div class="genres-heading">रचना विधाएं (${genres.length}${meta.id === 'saami' ? ' अध्याय' : ''})</div>
              <div class="genre-chips-container">${genreChips}</div>
            </div>
          </div>
          <div class="poet-card-action">
            <a class="enter-archive-btn" href="#/${meta.id}/">
              <span>रचनावली में प्रवेश करें</span>
              <span>→</span>
            </a>
          </div>
        </article>
      `;
    }).join('');

    if (el.hubStotrasSection) {
      const stotras = (catalog && Array.isArray(catalog.stotras)) ? catalog.stotras : [];
      el.hubStotrasSection.innerHTML = `
        <div class="hub-section-header">
          <h3>स्तोत्र एवं पवित्र ग्रंथ</h3>
          <p>अद्वैत वेदान्त एवं भक्ति परंपरा के पवित्र स्तोत्र — उसी महाकोश शैली में।</p>
        </div>
        <div class="sacred-stotrams-group">
          ${stotras.map(s => `
            <section class="sacred-stotram-section" aria-label="${escapeHTML(s.title)}">
              <div class="sacred-stotram-content">
                <div class="sacred-stotram-emblem">${escapeHTML(s.emblem || '')}</div>
                <div class="sacred-stotram-meta">
                  <h3>${escapeHTML(s.title || '')}</h3>
                  <div class="sacred-stotram-sub">${escapeHTML(s.subtitle || '')}</div>
                  <p>${escapeHTML(s.description || '')}</p>
                </div>
              </div>
              <a class="sacred-stotram-cta" href="${escapeHTML(s.url || '#/')}">
                <span>सम्पूर्ण पाठ पढ़ें</span>
                <span>→</span>
              </a>
            </section>
          `).join('')}
        </div>
      `;
    }

    if (el.hubFutureGrid && catalog && Array.isArray(catalog.future_poets)) {
      el.hubFutureGrid.innerHTML = catalog.future_poets.map(p => `
        <div class="future-poet-card">
          <div class="future-poet-emblem">${escapeHTML(p.emblem || '')}</div>
          <div class="future-poet-info">
            <h4>${escapeHTML(p.name || '')}${p.era ? ` (${escapeHTML(p.era)})` : ''}</h4>
            <p>${escapeHTML(p.highlight || p.tradition || '')}</p>
          </div>
        </div>
      `).join('');
    }
  }

  function renderContinueReading() {
    if (!el.hubContinueSection) return;
    const items = (state.recent || []).slice(0, 4);
    if (!items.length) {
      el.hubContinueSection.hidden = true;
      el.hubContinueSection.innerHTML = '';
      return;
    }
    el.hubContinueSection.hidden = false;
    el.hubContinueSection.innerHTML = `
      <div class="hub-section-header hub-continue-header">
        <h3>पढ़ना जारी रखें</h3>
        <a class="hub-section-link" href="#/recent">सभी हाल की रचनाएं →</a>
      </div>
      <div class="continue-grid">
        ${items.map(entry => {
          const poet = state.poets[entry.poetId];
          const poetName = (poet && poet.name) || entry.poetName || '';
          return `
            <a class="continue-card" href="${escapeHTML(recentHref(entry))}">
              <span class="continue-poet">${escapeHTML(poetName)}</span>
              <span class="continue-title">${escapeHTML(entry.title || entry.uid)}</span>
              <span class="continue-sub">${escapeHTML(entry.subtitle || '')}</span>
            </a>
          `;
        }).join('')}
      </div>
    `;
  }

  function recordRecent(entry) {
    if (!entry || !entry.poetId || !entry.uid) return;
    const key = `${entry.poetId}:${entry.uid}:${entry.compIndex || 0}`;
    state.recent = (state.recent || []).filter(r => `${r.poetId}:${r.uid}:${r.compIndex || 0}` !== key);
    state.recent.unshift(Object.assign({ ts: Date.now() }, entry));
    state.recent = state.recent.slice(0, MAX_RECENT);
    try {
      localStorage.setItem(RECENT_KEY, JSON.stringify(state.recent));
    } catch (_) { /* storage unavailable */ }
  }

  function hideAllMainViews() {
    if (el.welcomeView) el.welcomeView.style.display = 'none';
    if (el.poemView) el.poemView.style.display = 'none';
    if (el.genreBrowseView) el.genreBrowseView.style.display = 'none';
    resetReaderChrome();
  }

  function showLibraryPageShell(html) {
    if (state.currentPoet) {
      cancelSidebarScrollSave(true);
      saveSidebarState();
    }
    state.currentPoet = null;
    state.currentUid = null;
    state.currentWorkItem = null;
    state.activeCompositionIndex = null;
    state.poetView = null;
    state.sidebarMode = 'works';
    state.collectionUid = null;
    state.pendingSidebarScroll = null;
    state.currentRouteType = 'library';
    hideWordPopover();
    closeMobileSidebar();
    resetReaderChrome();
    document.body.removeAttribute('data-poet');
    if (el.hubView) el.hubView.style.display = 'none';
    if (el.poetWorkspace) el.poetWorkspace.style.display = 'none';
    if (el.libraryPageView) {
      el.libraryPageView.style.display = 'block';
      if (el.libraryPageContent) el.libraryPageContent.innerHTML = html;
    }
    updateHeaderForLibrary();
  }

  // View transitions
  function showHubView() {
    if (state.currentPoet) {
      cancelSidebarScrollSave(true);
      saveSidebarState();
    }
    state.currentPoet = null;
    state.currentUid = null;
    state.currentWorkItem = null;
    state.activeCompositionIndex = null;
    state.poetView = null;
    state.sidebarMode = 'works';
    state.collectionUid = null;
    state.pendingSidebarScroll = null;
    state.currentRouteType = 'hub';
    hideWordPopover();
    closeMobileSidebar();
    document.body.removeAttribute('data-poet');

    if (el.hubView) el.hubView.style.display = 'flex';
    if (el.poetWorkspace) el.poetWorkspace.style.display = 'none';
    if (el.libraryPageView) el.libraryPageView.style.display = 'none';
    hideAllMainViews();

    updateHeaderForLibrary();
    if (el.navHubBtn) el.navHubBtn.style.display = 'none';
    if (el.poetSwitcherBtn) el.poetSwitcherBtn.style.display = 'none';
    if (el.sidebarToggleBtn) el.sidebarToggleBtn.style.display = 'none';

    if (el.hubPoetsGrid && !el.hubPoetsGrid.dataset.rendered) {
      renderHubStatic();
      el.hubPoetsGrid.dataset.rendered = '1';
    }
    renderContinueReading();
    setBreadcrumb([]);
    window.scrollTo({ top: 0, behavior: smoothBehavior() });
  }

  function showPoetWorkspace(poetId) {
    const poet = state.poets[poetId];
    if (!poet) return;

    state.currentRouteType = 'poet';
    document.body.setAttribute('data-poet', poetId);
    closeMobileSidebar();

    if (el.hubView) el.hubView.style.display = 'none';
    if (el.libraryPageView) el.libraryPageView.style.display = 'none';
    if (el.poetWorkspace) el.poetWorkspace.style.display = 'flex';

    if (el.headerEmblem) el.headerEmblem.textContent = poet.emblem;
    if (el.headerMainTitle) el.headerMainTitle.textContent = poet.name;
    if (el.headerSubTitle) {
      const total = poet.meta && poet.meta.composition_total && poet.meta.composition_total > poet.total
        ? `${poet.total} works • ${poet.meta.composition_total.toLocaleString('en-US')} compositions`
        : `${poet.total} Masterpieces`;
      el.headerSubTitle.textContent = `${poet.name_en} • ${total}`;
    }
    if (el.navHubBtn) el.navHubBtn.style.display = 'inline-flex';
    if (el.sidebarToggleBtn) el.sidebarToggleBtn.style.display = 'inline-flex';

    const poetList = POET_ORDER.length ? POET_ORDER : Object.keys(state.poets);
    const currIdx = poetList.indexOf(poetId);
    const nextPoetId = poetList[(currIdx + 1) % poetList.length];
    const nextPoet = state.poets[nextPoetId];
    if (el.poetSwitcherBtn && nextPoet) {
      el.poetSwitcherBtn.style.display = 'inline-flex';
      if (el.poetSwitcherLabel) el.poetSwitcherLabel.textContent = nextPoet.name;
      const switcherIcon = document.getElementById('poet-switcher-icon');
      if (switcherIcon) switcherIcon.textContent = nextPoet.emblem;
      el.poetSwitcherBtn.title = `अगले कवि पर जाएं: ${nextPoet.name} (${nextPoet.total} रचनाएं)`;
      el.poetSwitcherBtn.onclick = () => {
        window.location.hash = `#/${nextPoetId}/`;
      };
    }

    if (el.sidebarPoetEmblem) el.sidebarPoetEmblem.textContent = poet.emblem;
    if (el.sidebarPoetName) el.sidebarPoetName.textContent = poet.name;

    applySidebarCollapsed();
    if (poet.manifestLoaded) {
      renderSidebarTabs(poet);
      renderSidebarList();
    } else {
      if (el.sidebarTabsContainer) {
        el.sidebarTabsContainer.innerHTML = '<div class="sidebar-loading-line" role="status" aria-live="polite" aria-busy="true"><span class="site-loading-spinner" aria-hidden="true"></span><span>सूची लोड हो रही है…</span></div>';
      }
      if (el.filteredCountBadge) el.filteredCountBadge.textContent = 'लोड हो रहा है…';
      if (el.kafiList) {
        el.kafiList.innerHTML = '<li class="sidebar-loading-item" role="status" aria-live="polite" aria-busy="true" style="padding:2.5rem 1rem;text-align:center;color:var(--text-faint);font-size:0.9rem;list-style:none;display:flex;align-items:center;justify-content:center;gap:0.5rem;"><span class="site-loading-spinner" aria-hidden="true"></span><span>सूची लोड हो रही है…</span></li>';
      }
    }
  }

  function getPoetDirectory(poet) {
    const meta = (poet && poet.meta) || {};
    if (meta.directory && Array.isArray(meta.directory.genres)) return meta.directory;
    const genres = Array.isArray(meta.genres) ? meta.genres : [];
    return {
      genres: genres.map(g => ({
        id: g.id,
        label: g.label,
        description: g.desc || '',
        count: Number(g.count) || 0,
        composition_count: Number(g.composition_count) || Number(g.count) || 0,
        line_count: Number(g.line_count) || 0,
        groups: []
      })),
      landing_groups: [],
      scope_groups: [],
      attributions: [],
      supplemental_work_count: 0,
      start_reading: null,
      featured: []
    };
  }

  function syncSidebarSearchUI(poet) {
    const placeholder = state.sidebarMode === 'collection'
      ? 'इस संग्रह की रचनाओं में खोजें…'
      : 'इस कवि की रचनाओं में खोजें...';
    if (el.sidebarSearchInput) {
      if (document.activeElement !== el.sidebarSearchInput || el.sidebarSearchInput.value !== state.searchQuery) {
        el.sidebarSearchInput.value = state.searchQuery || '';
      }
      el.sidebarSearchInput.placeholder = placeholder;
    }
    if (el.searchInput) {
      if (document.activeElement !== el.searchInput) el.searchInput.value = state.searchQuery || '';
    }
    if (el.sidebarSearchClear) el.sidebarSearchClear.hidden = !(state.searchQuery || '').trim();
    if (poet && state.currentPoet) {
      // Keep header search placeholder contextual while browsing a poet.
      if (el.searchInput) {
        el.searchInput.placeholder = state.sidebarMode === 'collection'
          ? 'इस संग्रह में खोजें…'
          : `खोजें: ${poet.name} की रचनाएं…`;
      }
    }
  }

  function syncPoetLandingUrl() {
    if (!state.currentPoet || state.currentRouteType !== 'poet') return;
    const route = parseHash();
    if (route.segs.length !== 1 || route.segs[0] !== state.currentPoet) return;
    if (!window.history || typeof window.history.replaceState !== 'function') return;
    const params = new URLSearchParams();
    if (state.currentFilter && state.currentFilter !== 'all') params.set('genre', state.currentFilter);
    const q = (state.searchQuery || '').trim();
    if (q) params.set('q', q);
    const qs = params.toString();
    const nextHash = `#/${state.currentPoet}/${qs ? `?${qs}` : ''}`;
    try {
      window.history.replaceState(null, '', nextHash);
    } catch (_) { /* ignore history failures */ }
  }

  function sidebarStorageKey(poetId) {
    return `poet:${poetId}`;
  }

  function getSavedWorksState(poetId) {
    const entry = getSavedSidebarState(sidebarStorageKey(poetId));
    return entry && entry.works && typeof entry.works === 'object' ? entry.works : null;
  }

  function getSavedCollectionState(poetId, uid) {
    const entry = getSavedSidebarState(sidebarStorageKey(poetId));
    const collections = entry && entry.collections && typeof entry.collections === 'object' ? entry.collections : {};
    return collections[uid] && typeof collections[uid] === 'object' ? collections[uid] : null;
  }

  function isWorksListContext() {
    return state.sidebarMode === 'works' &&
      (state.poetView === 'landing' || state.poetView === 'genre');
  }

  function cancelSidebarScrollSave(flush) {
    if (!state.sidebarScrollTimer) return;
    clearTimeout(state.sidebarScrollTimer);
    state.sidebarScrollTimer = null;
    if (flush) saveSidebarScrollOnly();
  }

  function saveSidebarState() {
    if (!state.currentPoet) return;
    const key = sidebarStorageKey(state.currentPoet);
    const entry = Object.assign({}, getSavedSidebarState(key) || {});
    const scrollTop = el.kafiList ? Number(el.kafiList.scrollTop) || 0 : 0;
    if (state.sidebarMode === 'collection' && state.collectionUid) {
      const collections = Object.assign({}, entry.collections || {});
      collections[state.collectionUid] = {
        limit: Math.max(COLLECTION_BATCH, Number(state.sidebarLimit) || COLLECTION_BATCH),
        scrollTop
      };
      entry.collections = collections;
    } else if (isWorksListContext()) {
      entry.works = {
        filter: state.currentFilter || 'all',
        query: state.searchQuery || '',
        limit: Math.max(SIDEBAR_BATCH, Number(state.sidebarLimit) || SIDEBAR_BATCH),
        scrollTop
      };
    } else {
      return;
    }
    state.sidebarStateMap[key] = entry;
    persistSidebarStateMap();
  }

  function saveSidebarScrollOnly() {
    if (!state.currentPoet) return;
    const key = sidebarStorageKey(state.currentPoet);
    const entry = Object.assign({}, getSavedSidebarState(key) || {});
    const scrollTop = el.kafiList ? Number(el.kafiList.scrollTop) || 0 : 0;
    if (state.sidebarMode === 'collection' && state.collectionUid) {
      const collections = Object.assign({}, entry.collections || {});
      const prev = collections[state.collectionUid] || {};
      collections[state.collectionUid] = {
        limit: Math.max(Number(prev.limit) || COLLECTION_BATCH, Number(state.sidebarLimit) || COLLECTION_BATCH),
        scrollTop
      };
      entry.collections = collections;
    } else if (isWorksListContext()) {
      const prev = entry.works || {};
      entry.works = {
        filter: prev.filter || state.currentFilter || 'all',
        query: typeof prev.query === 'string' ? prev.query : (state.searchQuery || ''),
        limit: Math.max(Number(prev.limit) || SIDEBAR_BATCH, Number(state.sidebarLimit) || SIDEBAR_BATCH),
        scrollTop
      };
    } else {
      return;
    }
    state.sidebarStateMap[key] = entry;
    persistSidebarStateMap();
  }

  function renderSidebarContextBar(poet) {
    if (!el.sidebarContextBar) return;
    if (state.sidebarMode === 'collection' && state.collectionUid) {
      const work = (state.currentWorkItem && state.currentWorkItem.uid === state.collectionUid)
        ? state.currentWorkItem
        : findManifestItemByUid(state.currentPoet, state.collectionUid);
      if (!work) {
        el.sidebarContextBar.hidden = true;
        el.sidebarContextBar.innerHTML = '';
        return;
      }
      const genreMeta = ((poet && poet.meta && poet.meta.genres) || []).find(g => g.id === work.genre);
      const genreLabel = genreMeta ? genreMeta.label : (work.genre_label || work.genre);
      const tocLen = Array.isArray(work.composition_toc) ? work.composition_toc.length : Number(work.composition_count || 0);
      el.sidebarContextBar.hidden = false;
      el.sidebarContextBar.innerHTML = `
        <a class="sidebar-back-link" href="${genreHash(state.currentPoet, work.genre)}">← ${escapeHTML(genreLabel)} की सूची</a>
        <div class="sidebar-context-title">${escapeHTML(work.title)}</div>
        <div class="sidebar-context-meta">${tocLen} रचनाएं${state.activeCompositionIndex ? ` • रचना ${escapeHTML(String(state.activeCompositionIndex))}` : ''}</div>
        ${state.poetView === 'collection'
          ? '<span class="sidebar-context-current">वर्तमान: संग्रह सूची</span>'
          : `<a class="sidebar-context-toc-link" href="${workHash(state.currentPoet, work)}">संग्रह सूची देखें →</a>`}
      `;
    } else {
      el.sidebarContextBar.hidden = true;
      el.sidebarContextBar.innerHTML = '';
    }
  }

  function renderSidebarTabs(poet) {
    if (!el.sidebarTabsContainer) return;
    if (state.sidebarMode === 'collection' && state.collectionUid) {
      const work = (state.currentWorkItem && state.currentWorkItem.uid === state.collectionUid)
        ? state.currentWorkItem
        : findManifestItemByUid(state.currentPoet, state.collectionUid);
      const workTitle = work ? work.title : 'संग्रह';
      el.sidebarTabsContainer.innerHTML = `
        <div class="sidebar-collection-mode">
          <span class="sidebar-collection-mode-label">संग्रह-सूची</span>
          <span class="sidebar-collection-mode-title">${escapeHTML(workTitle)}</span>
        </div>
      `;
      renderSidebarContextBar(poet);
      return;
    }

    const genres = Array.isArray(poet.meta.genres) ? poet.meta.genres : [];
    const directory = getPoetDirectory(poet);
    const countById = {};
    (directory.genres || []).forEach(g => { countById[g.id] = g.count; });
    const validFilter = state.currentFilter === 'all' || state.currentFilter === 'bookmarks' ||
      genres.some(g => g.id === state.currentFilter);
    if (!validFilter) state.currentFilter = 'all';
    const bookmarkCount = (Array.isArray(poet.manifest) ? poet.manifest : [])
      .filter(item => state.bookmarks.has(item.uid)).length;
    const options = [
      `<option value="all" ${state.currentFilter === 'all' ? 'selected' : ''}>सभी विधाएं (${poet.total})</option>`,
      ...genres.map(g => {
        const count = Number.isFinite(countById[g.id]) ? countById[g.id] : g.count;
        return `<option value="${escapeHTML(g.id)}" ${state.currentFilter === g.id ? 'selected' : ''}>${escapeHTML(g.label)} (${count})</option>`;
      }),
      `<option value="bookmarks" ${state.currentFilter === 'bookmarks' ? 'selected' : ''}>★ पसंदीदा (${bookmarkCount})</option>`
    ];
    el.sidebarTabsContainer.innerHTML = `
      <label class="sidebar-select-label" for="sidebar-genre-select">विधा / अनुभाग चुनें</label>
      <div class="sidebar-select-row">
        <select id="sidebar-genre-select" class="sidebar-genre-select" aria-label="विधा या अनुभाग चुनें">
          ${options.join('')}
        </select>
      </div>
    `;
    const select = document.getElementById('sidebar-genre-select');
    if (select) {
      select.onchange = () => {
        state.currentFilter = select.value || 'all';
        state.searchQuery = '';
        state.sidebarLimit = SIDEBAR_BATCH;
        state.pendingSidebarScroll = 0;
        syncSidebarSearchUI(poet);
        syncPoetLandingUrl();
        if (isShardedManifestPoet(poet) && !poet.manifestLoaded) {
          const loadToken = state.routeToken;
          if (el.kafiList) {
            el.kafiList.innerHTML = `<li class="sidebar-empty-state">सूची लोड हो रही है…</li>`;
          }
          const loader = state.currentFilter === 'bookmarks'
            ? ensureManifestForUids(poet.id, state.bookmarks, { token: loadToken })
            : ensureManifestForGenre(poet.id, state.currentFilter, { token: loadToken });
          loader.then(() => {
            if (loadToken !== state.routeToken || state.currentPoet !== poet.id) return;
            renderSidebarTabs(poet);
            renderSidebarList({ resetScroll: true });
            saveSidebarState();
          }).catch(err => {
            if (loadToken !== state.routeToken || state.currentPoet !== poet.id) return;
            showToast(err && err.message ? err.message : 'सूची लोड नहीं हो सकी');
          });
          return;
        }
        renderSidebarList({ resetScroll: true });
        saveSidebarState();
      };
    }
    renderSidebarContextBar(poet);
  }

  function getFilteredManifest() {
    const poet = state.poets[state.currentPoet];
    if (!poet) return [];
    let list = Array.isArray(poet.manifest) ? poet.manifest.slice() : [];

    if (state.currentFilter === 'bookmarks') {
      list = list.filter(item => state.bookmarks.has(item.uid));
    } else if (state.currentFilter !== 'all') {
      const wanted = normalizeGenre(state.currentFilter);
      list = list.filter(item => genreAlias(item.genre) === wanted);
    }

    const q = foldSearchText(state.searchQuery.trim());
    if (q) {
      list = list.filter(item => {
        const titleMatch = foldSearchText(item.title || '').includes(q);
        const lineMatch = foldSearchText(item.first_line || '').includes(q);
        const idMatch = String(item.id) === q;
        const themeMatch = foldSearchText(item.theme || '').includes(q);
        const themeEnMatch = foldSearchText(item.theme_en || '').includes(q);
        const groupMatch = foldSearchText(item.group_label || '').includes(q);
        const scopeMatch = foldSearchText(item.scope_label || '').includes(q);
        const attributionMatch = foldSearchText(item.attribution_label || '').includes(q);
        return titleMatch || lineMatch || idMatch || themeMatch || themeEnMatch ||
          groupMatch || scopeMatch || attributionMatch;
      });
    }
    return list;
  }

  function getFilteredCollectionToc() {
    const work = (state.currentWorkItem && state.currentWorkItem.uid === state.collectionUid)
      ? state.currentWorkItem
      : findManifestItemByUid(state.currentPoet, state.collectionUid);
    const toc = work && Array.isArray(work.composition_toc) ? work.composition_toc.slice() : [];
    const q = foldSearchText(state.searchQuery.trim());
    if (!q) return toc;
    return toc.filter(entry => {
      return foldSearchText(entry.title || '').includes(q) ||
        foldSearchText(entry.first_line || '').includes(q) ||
        String(entry.index) === q ||
        String(entry.sloka_num || '') === q;
    });
  }

  function buildSidebarGroups(poet, list) {
    const groups = [];
    if (state.currentFilter !== 'all' && state.currentFilter !== 'bookmarks') {
      const map = new Map();
      list.forEach(item => {
        const key = `${item.group_id || item.group_order || 'all'}`;
        if (!map.has(key)) {
          map.set(key, {
            id: key,
            label: item.group_label || item.genre_label || item.genre || '',
            order: Number(item.group_order) || 1,
            first: map.size,
            items: []
          });
        }
        map.get(key).items.push(item);
      });
      return Array.from(map.values()).sort((a, b) => (a.order - b.order) || (a.first - b.first));
    }
    const genreOrder = {};
    ((poet.meta && poet.meta.genres) || []).forEach((g, idx) => { genreOrder[g.id] = idx; });
    const map = new Map();
    list.forEach(item => {
      const key = item.genre || 'other';
      if (!map.has(key)) {
        map.set(key, {
          id: `genre-${key}`,
          label: item.genre_label || key,
          order: typeof genreOrder[key] === 'number' ? genreOrder[key] : 99,
          first: map.size,
          items: []
        });
      }
      map.get(key).items.push(item);
    });
    const grouped = Array.from(map.values()).sort((a, b) => (a.order - b.order) || (a.first - b.first));
    grouped.forEach(g => groups.push(g));
    return groups;
  }

  function renderSidebarList(options) {
    if (!el.kafiList) return;
    const opts = options || {};
    const prevScroll = Number(el.kafiList.scrollTop) || 0;
    const isCollection = state.sidebarMode === 'collection' && Boolean(state.collectionUid);

    if (isCollection) {
      const work = (state.currentWorkItem && state.currentWorkItem.uid === state.collectionUid)
        ? state.currentWorkItem
        : findManifestItemByUid(state.currentPoet, state.collectionUid);
      const allToc = work && Array.isArray(work.composition_toc) ? work.composition_toc : [];
      const list = getFilteredCollectionToc();
      if (el.filteredCountBadge) {
        el.filteredCountBadge.textContent = list.length === allToc.length
          ? `${list.length} रचनाएं`
          : `${list.length} / ${allToc.length} रचनाएं`;
      }
      if (!list.length) {
        el.kafiList.innerHTML = `
          <li class="sidebar-empty-state">
            ${allToc.length ? 'इस संग्रह में कोई रचना नहीं मिली।' : 'इस संग्रह की सूची उपलब्ध नहीं है।'}
          </li>
        `;
        return;
      }
      let limit = Math.max(COLLECTION_BATCH, Number(state.sidebarLimit) || COLLECTION_BATCH);
      if (state.activeCompositionIndex) {
        const activePos = list.findIndex(entry => Number(entry.index) === Number(state.activeCompositionIndex));
        if (activePos >= limit) {
          limit = Math.ceil((activePos + 1) / COLLECTION_BATCH) * COLLECTION_BATCH;
          state.sidebarLimit = limit;
        }
      }
      const shown = list.slice(0, limit);
      const rows = shown.map(entry => {
        const active = state.activeCompositionIndex && Number(entry.index) === Number(state.activeCompositionIndex)
          ? 'active'
          : '';
        const jumpHighlight = state.jumpHighlightUid === `${work.uid}:${entry.index}` ? ' jump-highlight' : '';
        const notes = [];
        if (Number(entry.note_count || 0) > 0) notes.push(`${entry.note_count} टिप्पणी`);
        if (Number(entry.variant_count || 0) > 0) notes.push(`${entry.variant_count} पाठांतर`);
        return `
          <li class="kafi-item collection-child ${active}${jumpHighlight}" tabindex="0" role="button" data-uid="${escapeHTML(work.uid)}" data-index="${escapeHTML(String(entry.index))}" id="item-${escapeHTML(work.uid)}-${escapeHTML(String(entry.index))}">
            <div class="kafi-item-header">
              <span class="kafi-index"># ${escapeHTML(String(entry.index))}</span>
              <span class="kafi-genre-pill">रचना</span>
            </div>
            <div class="kafi-item-title">${escapeHTML(entry.title || `रचना ${entry.index}`)}</div>
            <div class="kafi-item-firstline">${escapeHTML(entry.first_line || '')}</div>
            <div class="kafi-item-foot">
              <span class="kafi-collection-tag">${escapeHTML(String(entry.line_count || 0))} पंक्तियाँ</span>
              ${notes.length ? `<span class="kafi-scope-tag">${escapeHTML(notes.join(' • '))}</span>` : ''}
            </div>
          </li>
        `;
      }).join('');
      el.kafiList.innerHTML = `
        ${rows}
        ${list.length > limit ? `
          <li class="sidebar-more-row">
            <button type="button" class="sidebar-load-more" id="sidebar-load-more">और दिखाएं (${list.length - limit} शेष)</button>
          </li>
        ` : ''}
      `;
      const loadMore = document.getElementById('sidebar-load-more');
      if (loadMore) {
        loadMore.onclick = () => {
          state.sidebarLimit = limit + COLLECTION_BATCH;
          saveSidebarState();
          renderSidebarList();
        };
      }
      el.kafiList.querySelectorAll('.kafi-item').forEach(itemEl => {
        const activate = () => {
          const index = Number(itemEl.dataset.index);
          if (!work || !index) return;
          closeMobileSidebar();
          const target = compositionHash(state.currentPoet, work, index);
          if (window.location.hash !== target) window.location.hash = target;
        };
        itemEl.addEventListener('click', activate);
        itemEl.addEventListener('keydown', ev => {
          if (ev.key === 'Enter' || ev.key === ' ') {
            ev.preventDefault();
            activate();
          }
        });
      });
    } else {
      const poet = state.poets[state.currentPoet];
      if (!poet) return;
      const list = getFilteredManifest();
      const manifest = Array.isArray(poet.manifest) ? poet.manifest : [];
      const total = manifest.length;
      const filterScopedTotal = (state.currentFilter === 'all' || !state.currentFilter)
        ? total
        : (state.currentFilter === 'bookmarks'
          ? manifest.filter(item => state.bookmarks.has(item.uid)).length
          : ((poet.meta.genres || []).find(g => g.id === state.currentFilter) || {}).count || total);
      if (el.filteredCountBadge) {
        el.filteredCountBadge.textContent = list.length === filterScopedTotal
          ? `${list.length} रचनाएं`
          : `${list.length} / ${filterScopedTotal} रचनाएं`;
      }
      if (!list.length) {
        let emptyMsg = 'कोई रचना नहीं मिली।';
        if (isShardedManifestPoet(poet) && !poet.manifestLoaded && state.currentFilter !== 'bookmarks' && !(state.searchQuery || '').trim()) {
          emptyMsg = 'सूची देखने के लिए ऊपर विधा चुनें या दाईं ओर से कोई संग्रह खोलें।';
        } else if (state.currentFilter === 'bookmarks') {
          emptyMsg = 'अभी कोई पसंदीदा नहीं। किसी रचना पर ☆ दबाकर जोड़ें।';
        } else if ((state.searchQuery || '').trim()) {
          emptyMsg = 'खोज से मेल खाती कोई रचना नहीं मिली।';
        }
        el.kafiList.innerHTML = `<li class="sidebar-empty-state">${escapeHTML(emptyMsg)}</li>`;
        return;
      }
      const groups = buildSidebarGroups(poet, list);
      let limit = Math.max(SIDEBAR_BATCH, Number(state.sidebarLimit) || SIDEBAR_BATCH);
      if (state.currentUid) {
        const flat = [];
        groups.forEach(group => group.items.forEach(item => flat.push(item)));
        const activePos = flat.findIndex(item => item.uid === state.currentUid);
        if (activePos >= limit) {
          limit = Math.ceil((activePos + 1) / SIDEBAR_BATCH) * SIDEBAR_BATCH;
          state.sidebarLimit = limit;
        }
      }
      let remaining = limit;
      let totalShown = 0;
      const htmlParts = [];
      groups.forEach(group => {
        if (remaining <= 0) return;
        const slice = group.items.slice(0, remaining);
        if (!slice.length) return;
        remaining -= slice.length;
        totalShown += slice.length;
        htmlParts.push(`
          <li class="sidebar-group-heading" data-group-id="${escapeHTML(group.id)}">
            <span class="sidebar-group-label">${escapeHTML(group.label)}</span>
            <span class="sidebar-group-count">${group.items.length}</span>
          </li>
        `);
        slice.forEach(item => {
          const isActive = item.uid === state.currentUid ? 'active' : '';
          const jumpHighlight = state.jumpHighlightUid === item.uid ? ' jump-highlight' : '';
          const isBookmarked = state.bookmarks.has(item.uid);
          const genreLabel = item.genre_label || item.genre;
          const compCount = Number(item.composition_count || 1);
          const hasToc = Array.isArray(item.composition_toc) && item.composition_toc.length > 1;
          const collectionTag = (compCount > 1 || hasToc)
            ? `<span class="kafi-collection-tag">${compCount > 1 ? compCount : item.composition_toc.length} रचनाएं</span>`
            : '';
          const attributionTag = item.attribution_label
            ? `<span class="kafi-scope-tag attribution-tag">${escapeHTML(item.attribution_label)}</span>`
            : '';
          htmlParts.push(`
            <li class="kafi-item ${isActive}${jumpHighlight}" tabindex="0" role="button" data-uid="${escapeHTML(item.uid)}" data-id="${escapeHTML(String(item.id))}" data-genre="${escapeHTML(item.genre || '')}" data-group="${escapeHTML(item.group_id || '')}" id="item-${escapeHTML(item.uid)}">
              <div class="kafi-item-header">
                <span class="kafi-index"># ${escapeHTML(String(item.id))}</span>
                <span class="kafi-genre-pill">${escapeHTML(genreLabel)}</span>
              </div>
              <div class="kafi-item-title">${escapeHTML(item.title)}</div>
              <div class="kafi-item-firstline">${escapeHTML(item.first_line || '')}</div>
              <div class="kafi-item-foot">
                ${collectionTag}
                ${attributionTag}
                ${isBookmarked ? '<span class="kafi-bookmark-flag">★ पसंदीदा</span>' : ''}
                <button type="button" class="kafi-bookmark-btn ${isBookmarked ? 'active' : ''}" data-bookmark-uid="${escapeHTML(item.uid)}" aria-label="${isBookmarked ? 'पसंदीदा से हटाएं' : 'पसंदीदा में जोड़ें'}" title="${isBookmarked ? 'पसंदीदा से हटाएं' : 'पसंदीदा में जोड़ें'}">${isBookmarked ? '★' : '☆'}</button>
              </div>
            </li>
          `);
        });
      });
      if (list.length > totalShown) {
        htmlParts.push(`
          <li class="sidebar-more-row">
            <button type="button" class="sidebar-load-more" id="sidebar-load-more">और दिखाएं (${list.length - totalShown} शेष)</button>
          </li>
        `);
      }
      el.kafiList.innerHTML = htmlParts.join('');
      const loadMore = document.getElementById('sidebar-load-more');
      if (loadMore) {
        loadMore.onclick = () => {
          state.sidebarLimit = limit + SIDEBAR_BATCH;
          saveSidebarState();
          renderSidebarList();
        };
      }
      el.kafiList.querySelectorAll('.kafi-item').forEach(itemEl => {
        const activate = () => {
          const uid = itemEl.dataset.uid;
          const item = findManifestItemByUid(state.currentPoet, uid);
          if (!item) return;
          const target = workHash(state.currentPoet, item);
          closeMobileSidebar();
          if (window.location.hash === target) return;
          window.location.hash = target;
        };
        itemEl.addEventListener('click', ev => {
          const star = ev && ev.target && ev.target.closest ? ev.target.closest('.kafi-bookmark-btn') : null;
          if (star) return;
          activate();
        });
        itemEl.addEventListener('keydown', ev => {
          if (ev.target && ev.target.closest && ev.target.closest('.kafi-bookmark-btn')) return;
          if (ev.key === 'Enter' || ev.key === ' ') {
            ev.preventDefault();
            activate();
          }
        });
      });
      el.kafiList.querySelectorAll('.kafi-bookmark-btn').forEach(btn => {
        btn.addEventListener('click', ev => {
          ev.stopPropagation();
          toggleBookmark(btn.dataset.bookmarkUid);
        });
      });
    }

    if (state.pendingSidebarScroll !== null && state.pendingSidebarScroll !== undefined) {
      const desired = Number(state.pendingSidebarScroll) || 0;
      state.pendingSidebarScroll = null;
      el.kafiList.scrollTop = desired;
    } else if (opts.resetScroll) {
      el.kafiList.scrollTop = 0;
    } else if (!opts.scrollActive) {
      el.kafiList.scrollTop = prevScroll;
    }
    if (opts.scrollActive) {
      const activeEl = el.kafiList.querySelector ? el.kafiList.querySelector('.kafi-item.active') : null;
      if (activeEl && activeEl.scrollIntoView) {
        try { activeEl.scrollIntoView({ block: 'nearest' }); } catch (_) { activeEl.scrollIntoView(); }
      } else if (el.kafiList.querySelectorAll) {
        // Lightweight fallback for environments without Element.querySelector.
        let fallbackEl = null;
        try {
          el.kafiList.querySelectorAll('.kafi-item.active').forEach(node => {
            if (!fallbackEl) fallbackEl = node;
          });
        } catch (_) { /* ignore */ }
        if (fallbackEl && fallbackEl.scrollIntoView) {
          try { fallbackEl.scrollIntoView({ block: 'nearest' }); } catch (_) { fallbackEl.scrollIntoView(); }
        }
      }
    }
  }

  function jumpToSidebarNumber(rawValue) {
    const value = parseInt(String(rawValue === undefined || rawValue === null ? '' : rawValue).trim(), 10);
    if (!Number.isFinite(value) || value < 1) {
      showToast('कृपया सही क्रमांक दर्ज करें');
      return;
    }
    if (state.sidebarMode === 'collection' && state.collectionUid) {
      const work = (state.currentWorkItem && state.currentWorkItem.uid === state.collectionUid)
        ? state.currentWorkItem
        : findManifestItemByUid(state.currentPoet, state.collectionUid);
      const toc = work && Array.isArray(work.composition_toc) ? work.composition_toc : [];
      const entry = toc.find(t => Number(t.index) === value) || toc[value - 1];
      if (!entry) {
        showToast(`रचना क्रमांक ${value} इस संग्रह में नहीं है`);
        return;
      }
      closeMobileSidebar();
      const target = compositionHash(state.currentPoet, work, entry.index);
      if (window.location.hash === target) handleRoute();
      else window.location.hash = target;
      if (el.sidebarJumpInput) el.sidebarJumpInput.value = '';
      return;
    }
    const list = getFilteredManifest();
    let target = list.find(item => Number(item.id) === value);
    if (!target) target = list[value - 1];
    if (!target) {
      showToast(`क्रमांक ${value} सूची में नहीं है`);
      return;
    }
    const idx = list.indexOf(target);
    if (state.sidebarLimit < idx + 1) {
      state.sidebarLimit = Math.ceil((idx + 1) / SIDEBAR_BATCH) * SIDEBAR_BATCH;
    }
    state.jumpHighlightUid = target.uid;
    renderSidebarList({ resetScroll: true });
    const itemEl = document.getElementById(`item-${target.uid}`);
    if (itemEl) {
      if (itemEl.scrollIntoView) {
        try { itemEl.scrollIntoView({ block: 'center', behavior: smoothBehavior() }); } catch (_) { itemEl.scrollIntoView(); }
      }
      if (itemEl.focus) {
        try { itemEl.focus({ preventScroll: true }); } catch (_) { try { itemEl.focus(); } catch (_) {} }
      }
    }
    if (el.sidebarJumpInput) el.sidebarJumpInput.value = '';
    showToast(`क्रमांक ${target.id} पर पहुँचे`);
    clearTimeout(jumpHighlightTimer);
    jumpHighlightTimer = setTimeout(() => {
      state.jumpHighlightUid = null;
      const node = document.getElementById(`item-${target.uid}`);
      if (node && node.classList) node.classList.remove('jump-highlight');
    }, 2200);
  }

  function applySidebarSearchNow() {
    state.sidebarLimit = state.sidebarMode === 'collection' ? COLLECTION_BATCH : SIDEBAR_BATCH;
    state.pendingSidebarScroll = 0;
    syncPoetLandingUrl();
    renderSidebarList({ resetScroll: true });
    saveSidebarState();
  }

  function scheduleSidebarSearch(value, immediate) {
    state.searchQuery = value === undefined || value === null ? '' : String(value);
    syncSidebarSearchUI(state.poets[state.currentPoet]);
    clearTimeout(state.sidebarSearchTimer);
    if (immediate || !state.searchQuery.trim()) {
      state.sidebarSearchTimer = null;
      applySidebarSearchNow();
      return;
    }
    state.sidebarSearchTimer = setTimeout(() => {
      state.sidebarSearchTimer = null;
      applySidebarSearchNow();
    }, SIDEBAR_SEARCH_DEBOUNCE);
  }

  function handleLandingStatAction(action) {
    if (!state.currentPoet || !action) return;
    const poetId = state.currentPoet;
    if (action === 'works') {
      const hash = `#/${poetId}/all/`;
      if (window.location.hash === hash) handleRoute();
      else window.location.hash = hash;
      return;
    }
    if (action === 'compositions') {
      const hash = buildSearchHash('', poetId, '');
      if (window.location.hash === hash) handleRoute();
      else window.location.hash = hash;
      return;
    }
    if (action === 'lines') {
      const hash = buildSearchHash('', poetId, '', '', 'original');
      if (window.location.hash === hash) handleRoute();
      else window.location.hash = hash;
      return;
    }
    if (action === 'genres') {
      const grid = document.getElementById('welcome-genres-grid');
      if (grid && typeof grid.scrollIntoView === 'function') {
        grid.scrollIntoView({ behavior: smoothBehavior(), block: 'start' });
      }
      const firstCard = grid && typeof grid.querySelector === 'function'
        ? grid.querySelector('.genre-highlight-card')
        : null;
      if (firstCard && typeof firstCard.focus === 'function') {
        try { firstCard.focus({ preventScroll: true }); } catch (_) {
          try { firstCard.focus(); } catch (__) {}
        }
      }
    }
  }

  function showPoetWelcome() {
    state.currentUid = null;
    state.currentWorkItem = null;
    state.activeCompositionIndex = null;
    state.currentPoemContext = null;
    hideWordPopover();
    closeMobileSidebar();
    hideAllMainViews();
    if (el.welcomeView) el.welcomeView.style.display = 'block';

    const poet = state.poets[state.currentPoet];
    if (!poet) return;
    const meta = poet.meta || {};
    const directory = getPoetDirectory(poet);
    const genreMetaList = Array.isArray(meta.genres) ? meta.genres : [];
    const genreById = {};
    (directory.genres || []).forEach(g => { genreById[g.id] = g; });
    genreMetaList.forEach(g => {
      if (!genreById[g.id]) {
        genreById[g.id] = {
          id: g.id, label: g.label, description: g.desc || '', count: Number(g.count) || 0,
          composition_count: Number(g.count) || 0, line_count: 0, groups: []
        };
      }
    });

    const titleEl = document.getElementById('poet-welcome-title');
    const subEl = document.getElementById('poet-welcome-sub');
    const descEl = document.getElementById('poet-welcome-desc');
    const gridEl = document.getElementById('welcome-genres-grid');
    const totalWorks = Number(meta.total_works || poet.total) || 0;
    const totalCompositions = Number(meta.composition_total) || totalWorks;
    const totalLines = Number(meta.line_total) || 0;
    const genreWord = poet.id === 'saami' ? 'अध्याय' : 'विधाएं';

    if (titleEl) titleEl.textContent = `${poet.name} : सम्पूर्ण रचनावली`;
    if (subEl) {
      const compTotal = totalCompositions && totalCompositions > totalWorks
        ? ` • ${totalCompositions.toLocaleString('en-US')} रचनाएं`
        : '';
      subEl.textContent = `${poet.name_en} : Complete Trilingual Edition (${totalWorks} कार्य${compTotal})`;
    }
    if (descEl) descEl.innerHTML = escapeHTML(meta.description || '');

    if (el.welcomeStatsRow) {
      const stats = [
        {
          num: totalWorks.toLocaleString('en-US'),
          label: 'कार्य',
          action: 'works',
          title: 'सभी कार्य देखें',
          ariaLabel: `${totalWorks} कार्य देखें`
        },
        {
          num: totalCompositions.toLocaleString('en-US'),
          label: 'रचनाएं',
          action: 'compositions',
          title: 'इस कवि की सभी रचनाएं खोजें',
          ariaLabel: `${totalCompositions} रचनाएं देखें`
        },
        {
          num: totalLines.toLocaleString('en-US'),
          label: 'पंक्तियाँ',
          action: 'lines',
          title: 'मूल पंक्तियों में खोजें',
          ariaLabel: `${totalLines} पंक्तियों में खोजें`
        },
        {
          num: String(genreMetaList.length),
          label: genreWord,
          action: 'genres',
          title: 'विधाएं एवं संग्रह देखें',
          ariaLabel: `${genreMetaList.length} ${genreWord} देखें`
        }
      ];
      el.welcomeStatsRow.innerHTML = stats.map(stat => `
        <button type="button" class="landing-stat" data-stat-action="${escapeHTML(stat.action)}" title="${escapeHTML(stat.title)}" aria-label="${escapeHTML(stat.ariaLabel)}">
          <span class="landing-stat-num">${escapeHTML(stat.num)}</span>
          <span class="landing-stat-label">${escapeHTML(stat.label)}</span>
        </button>
      `).join('');
    }

    if (el.welcomeContinueSlot) {
      const poetRecent = (state.recent || [])
        .filter(entry => entry && entry.poetId === poet.id)
        .slice(0, 3);
      if (!poetRecent.length) {
        el.welcomeContinueSlot.hidden = true;
        el.welcomeContinueSlot.innerHTML = '';
      } else {
        el.welcomeContinueSlot.hidden = false;
        el.welcomeContinueSlot.innerHTML = `
          <div class="poet-continue-header">
            <span class="poet-continue-heading">इस कवि में पढ़ना जारी रखें</span>
            <a class="poet-continue-all" href="#/recent">सभी →</a>
          </div>
          <div class="poet-continue-grid">
            ${poetRecent.map(entry => `
              <a class="poet-continue-card" href="${escapeHTML(recentHref(entry))}">
                <span class="poet-continue-title">${escapeHTML(entry.title || entry.uid)}</span>
                <span class="poet-continue-sub">${escapeHTML(entry.subtitle || '')}</span>
              </a>
            `).join('')}
          </div>
        `;
      }
    }

    function genreCardHtml(g) {
      const groups = Array.isArray(g.groups) ? g.groups : [];
      const compCount = Number(g.composition_count) || Number(g.count) || 0;
      const lineCount = Number(g.line_count) || 0;
      let chips = '';
      if (groups.length > 1) {
        chips = groups.slice(0, 4).map(gr => `
          <span class="genre-subgroup-chip" title="${escapeHTML(gr.label)}">
            ${escapeHTML(gr.label)} <b>${Number(gr.count) || 0}</b>
          </span>
        `).join('');
        if (groups.length > 4) {
          chips += `<span class="genre-subgroup-chip more">+${groups.length - 4} और</span>`;
        }
      } else if (groups.length === 1 && groups[0].label && groups[0].label !== g.label) {
        chips = `<span class="genre-subgroup-chip">${escapeHTML(groups[0].label)} <b>${Number(groups[0].count) || 0}</b></span>`;
      }
      return `
        <a class="genre-highlight-card" href="${genreHash(poet.id, g.id)}" data-genre-id="${escapeHTML(g.id)}">
          <div class="genre-card-title">
            <span>${escapeHTML(g.label)}</span>
            <span class="chip-count">${Number(g.count) || 0}</span>
          </div>
          <p class="genre-card-desc">${escapeHTML(g.description || 'संग्रह देखने हेतु क्लिक करें')}</p>
          <div class="genre-card-meta">
            <span>${compCount} रचनाएं</span>
            <span>${lineCount} पंक्तियाँ</span>
          </div>
          ${chips ? `<div class="genre-subgroup-chips">${chips}</div>` : ''}
          ${groups.length > 1 ? `<div class="genre-card-groups-note">${groups.length} उपसमूह • विभाजित सूची</div>` : ''}
        </a>
      `;
    }

    if (gridEl) {
      const landingGroups = Array.isArray(directory.landing_groups) ? directory.landing_groups : [];
      if (landingGroups.length) {
        const rendered = new Set();
        let html = '';
        landingGroups.forEach(lg => {
          const ids = Array.isArray(lg.genre_ids) ? lg.genre_ids : [];
          const groupGenres = ids.map(id => genreById[id]).filter(g => g && !rendered.has(g.id));
          if (!groupGenres.length) return;
          groupGenres.forEach(g => rendered.add(g.id));
          html += `
            <div class="landing-group-block" data-landing-group="${escapeHTML(lg.id || '')}">
              <div class="landing-group-heading">
                <span>${escapeHTML(lg.label || '')}</span>
                <span class="landing-group-count">${groupGenres.length} ${genreWord}</span>
              </div>
              <div class="landing-group-grid">${groupGenres.map(genreCardHtml).join('')}</div>
            </div>
          `;
        });
        const missing = genreMetaList.map(g => genreById[g.id]).filter(g => g && !rendered.has(g.id));
        if (missing.length) {
          html += `<div class="landing-group-block"><div class="landing-group-grid">${missing.map(genreCardHtml).join('')}</div></div>`;
        }
        gridEl.innerHTML = html;
      } else {
        gridEl.innerHTML = genreMetaList.map(g => {
          const enriched = genreById[g.id] || {
            id: g.id, label: g.label, description: g.desc || '', count: Number(g.count) || 0,
            composition_count: Number(g.count) || 0, line_count: 0, groups: []
          };
          return genreCardHtml(enriched);
        }).join('');
      }
    }

    if (el.welcomeScopeNotes) {
      const scopeGroups = Array.isArray(directory.scope_groups) ? directory.scope_groups : [];
      const nonCoreScopes = scopeGroups.filter(s => s.id !== 'canonical_core' && s.id !== 'supplemental');
      const attributions = Array.isArray(directory.attributions) ? directory.attributions : [];
      const supplementalCount = Number(directory.supplemental_work_count) || 0;
      if (!nonCoreScopes.length && !attributions.length && !supplementalCount) {
        el.welcomeScopeNotes.hidden = true;
        el.welcomeScopeNotes.innerHTML = '';
      } else {
        el.welcomeScopeNotes.hidden = false;
        const core = scopeGroups.find(s => s.id === 'canonical_core');
        el.welcomeScopeNotes.innerHTML = `
          <div class="scope-notes-card">
            <div class="scope-notes-title">📚 संकलन-सीमा एवं श्रेय सूचना</div>
            ${core ? `<p class="scope-notes-summary">मुख्य संकलन: <strong>${Number(core.count) || 0}</strong> कार्य • <strong>${Number(core.composition_count) || 0}</strong> रचनाएं • <strong>${Number(core.line_count) || 0}</strong> पंक्तियाँ</p>` : ''}
            ${nonCoreScopes.length ? `
              <div class="scope-chip-row">
                ${nonCoreScopes.map(s => `
                  <span class="scope-chip" data-scope="${escapeHTML(s.id)}">
                    ${escapeHTML(s.label || s.id)} <b>${Number(s.count) || 0}</b> कार्य • ${Number(s.composition_count) || 0} रचनाएं
                  </span>
                `).join('')}
              </div>
            ` : ''}
            ${supplementalCount && nonCoreScopes.length ? `
              <p class="scope-supplemental-summary">मुख्य संकलन के अतिरिक्त कुल <strong>${supplementalCount}</strong> परिशिष्ट / पूरक कार्य सम्मिलित हैं।</p>
            ` : ''}
            ${attributions.length ? `
              <p class="scope-attr-note">
                श्रेय-सहित रचनाएं:
                ${attributions.map(a => `<span class="attribution-chip">${escapeHTML(a.label || a.author || '')} <b>${Number(a.count) || 0}</b></span>`).join(' ')}
              </p>
            ` : ''}
          </div>
        `;
      }
    }

    if (el.welcomeFeatured) {
      const featured = Array.isArray(directory.featured) ? directory.featured : [];
      if (!featured.length) {
        el.welcomeFeatured.hidden = true;
        el.welcomeFeatured.innerHTML = '';
      } else {
        el.welcomeFeatured.hidden = false;
        el.welcomeFeatured.innerHTML = `
          <div class="landing-subheading">विशेष रूप से पढ़ें</div>
          <div class="featured-grid">
            ${featured.map(ref => `
              <a class="featured-card" href="${directoryRefHref(poet.id, ref)}" data-featured-genre="${escapeHTML(ref.genre || '')}">
                <span class="featured-genre">${escapeHTML(ref.genre_label || ref.genre || '')}</span>
                <span class="featured-title">${escapeHTML(ref.title || '')}</span>
                <span class="featured-firstline">${escapeHTML(ref.first_line || '')}</span>
                ${ref.is_collection ? '<span class="featured-badge">संग्रह • पहली रचना</span>' : ''}
              </a>
            `).join('')}
          </div>
        `;
      }
    }

    if (el.welcomeStartBtn) {
      const startRef = directory.start_reading;
      if (startRef) {
        const href = directoryRefHref(poet.id, startRef);
        el.welcomeStartBtn.hidden = false;
        el.welcomeStartBtn.setAttribute('href', href);
        el.welcomeStartBtn.innerHTML = '<span>पढ़ना शुरू करें</span> <span>→</span>';
        el.welcomeStartBtn.title = startRef.title || '';
        el.welcomeStartBtn.setAttribute('aria-label', `पढ़ना शुरू करें: ${startRef.title || ''}`);
      } else {
        el.welcomeStartBtn.hidden = true;
        el.welcomeStartBtn.removeAttribute('href');
      }
    }

    if (el.welcomeSearchBtn) {
      el.welcomeSearchBtn.setAttribute('href', buildSearchHash('', poet.id, ''));
      el.welcomeSearchBtn.setAttribute('aria-label', `${poet.name} की रचनाओं में पूर्ण-पाठ खोजें`);
    }

    if (el.kafiList && el.kafiList.querySelectorAll) {
      el.kafiList.querySelectorAll('.kafi-item').forEach(i => i.classList.remove('active'));
    }
    setBreadcrumb([{ label: poet.name, href: `#/${poet.id}/` }]);
    window.scrollTo({ top: 0, behavior: smoothBehavior() });
  }

  // Lazy data loading (flat legacy + generic sharded manifest/search loaders)
  function isShardedManifestPoet(poet) {
    return Boolean(poet && poet.meta && poet.meta.manifest_sharded);
  }

  function isShardedSearchPoet(poetId) {
    const entry = catalog && catalog.search && catalog.search.poets && catalog.search.poets[poetId];
    return Boolean(entry && entry.sharded);
  }

  function mergePoetManifestEntries(poet, entries) {
    const byUid = poet.manifestByUid instanceof Map ? poet.manifestByUid : new Map();
    (entries || []).forEach(item => {
      if (item && item.uid) byUid.set(item.uid, item);
    });
    const merged = Array.from(byUid.values()).sort((a, b) => {
      const ao = Number(a.canonical_order || 0);
      const bo = Number(b.canonical_order || 0);
      if (ao !== bo) return ao - bo;
      return Number(a.id || 0) - Number(b.id || 0);
    });
    poet.manifest = merged;
    poet.manifestByUid = byUid;
    return merged;
  }

  function ensureManifestIndexLoaded(poetId) {
    const poet = state.poets[poetId];
    if (!poet) return Promise.reject(new Error(`Unknown poet: ${poetId}`));
    if (poet.manifestLoaded) return Promise.resolve(poet.manifestIndex || null);
    if (poet.manifestIndex) return Promise.resolve(poet.manifestIndex);
    const url = poet.meta && poet.meta.manifest_url;
    if (!url) return Promise.reject(new Error(`No manifest URL for ${poetId}`));
    const key = `manifest-index:${poetId}`;
    if (state.loadingPromises[key]) return state.loadingPromises[key];

    const p = fetch(url, { cache: 'no-cache' })
      .then(response => {
        if (!response.ok) throw new Error(`HTTP ${response.status} while loading ${url}`);
        return response.json();
      })
      .then(doc => {
        delete state.loadingPromises[key];
        if (Array.isArray(doc)) {
          // Legacy flat poet manifest path unchanged.
          poet.manifest = doc;
          poet.manifestByUid = new Map(doc.map(item => [item.uid, item]));
          poet.manifestLoaded = true;
          return null;
        }
        if (doc && doc.kind === 'poet_manifest_index' && Array.isArray(doc.shards)) {
          poet.manifestIndex = doc;
          if (!Array.isArray(poet.manifest)) poet.manifest = [];
          if (!(poet.manifestByUid instanceof Map)) poet.manifestByUid = new Map();
          return doc;
        }
        throw new Error(`Invalid manifest for ${poetId}`);
      })
      .catch(err => {
        delete state.loadingPromises[key];
        throw err;
      });
    state.loadingPromises[key] = p;
    return p;
  }

  function ensureManifestShardsLoaded(poetId, shardMetas, opts) {
    const poet = state.poets[poetId];
    if (!poet) return Promise.reject(new Error(`Unknown poet: ${poetId}`));
    const options = opts || {};
    const token = options.token;
    const onProgress = typeof options.onProgress === 'function' ? options.onProgress : null;
    const list = Array.isArray(shardMetas) ? shardMetas : [];
    const total = list.length;

    let done = 0;
    const loadOne = (meta) => {
      const cacheKey = `${meta.id}:${meta.version || ''}`;
      if (poet.manifestShardCache[cacheKey]) {
        done += 1;
        if (onProgress) onProgress(done, total, meta);
        return Promise.resolve(poet.manifestShardCache[cacheKey]);
      }
      const pKey = `manifest-shard:${poetId}:${cacheKey}`;
      if (state.loadingPromises[pKey]) return state.loadingPromises[pKey];
      const sp = fetch(meta.url, { cache: 'no-cache' })
        .then(response => {
          if (!response.ok) throw new Error(`HTTP ${response.status} while loading ${meta.url}`);
          return response.json();
        })
        .then(entries => {
          delete state.loadingPromises[pKey];
          if (!Array.isArray(entries)) throw new Error(`Invalid manifest shard ${poetId}:${meta.id}`);
          poet.manifestShardCache[cacheKey] = entries;
          poet.manifestLoadedShardIds.add(meta.id);
          mergePoetManifestEntries(poet, entries);
          if (poet.manifestIndex && Array.isArray(poet.manifestIndex.shards) &&
              poet.manifestIndex.shards.every(s => poet.manifestLoadedShardIds.has(s.id))) {
            poet.manifestLoaded = true;
          }
          done += 1;
          if (onProgress) onProgress(done, total, meta);
          return entries;
        })
        .catch(err => {
          delete state.loadingPromises[pKey];
          throw err;
        });
      state.loadingPromises[pKey] = sp;
      return sp;
    };

    let chain = Promise.resolve();
    list.forEach(meta => {
      chain = chain.then(() => {
        if (token !== undefined && token !== state.routeToken) return null;
        return loadOne(meta);
      });
    });
    return chain.then(() => poet.manifest || []);
  }

  function ensureManifestForGenre(poetId, genreId, opts) {
    const poet = state.poets[poetId];
    if (!poet) return Promise.reject(new Error(`Unknown poet: ${poetId}`));
    if (!isShardedManifestPoet(poet)) return ensureManifestLoaded(poetId, opts);
    return ensureManifestIndexLoaded(poetId).then(index => {
      if (!index) return poet.manifest || [];
      if (opts && opts.token !== undefined && opts.token !== state.routeToken) return poet.manifest || [];
      const wanted = genreId ? normalizeGenre(genreId) : 'all';
      const matching = (wanted === 'all' || !wanted)
        ? index.shards
        : index.shards.filter(s => genreAlias(s.genre) === wanted);
      return ensureManifestShardsLoaded(poetId, matching.length ? matching : index.shards, opts);
    });
  }

  function ensureManifestForWork(poetId, genre, id, opts) {
    const poet = state.poets[poetId];
    if (!poet) return Promise.reject(new Error(`Unknown poet: ${poetId}`));
    if (!isShardedManifestPoet(poet)) return ensureManifestLoaded(poetId, opts);
    return ensureManifestIndexLoaded(poetId).then(index => {
      if (!index) return poet.manifest || [];
      if (opts && opts.token !== undefined && opts.token !== state.routeToken) return poet.manifest || [];
      const wanted = normalizeGenre(genre);
      const numId = Number(id);
      const matching = index.shards.filter(
        s => genreAlias(s.genre) === wanted && numId >= Number(s.id_min) && numId <= Number(s.id_max)
      );
      return ensureManifestShardsLoaded(poetId, matching, opts);
    });
  }

  function parsePoetUidParts(poetId, uid) {
    const s = String(uid || '');
    const prefix = poetId.startsWith('sant-') ? poetId.slice(5) : poetId;
    const m = s.match(/^([a-z0-9]+)_([a-z0-9]+)_(\d+)$/);
    if (!m) return null;
    if (m[1] !== prefix && m[1] !== poetId.replace(/-/g, '_')) return null;
    return { genre: normalizeGenre(m[2]), id: parseInt(m[3], 10) };
  }

  function ensureManifestForUids(poetId, uidIterable, opts) {
    const poet = state.poets[poetId];
    if (!poet) return Promise.reject(new Error(`Unknown poet: ${poetId}`));
    if (!isShardedManifestPoet(poet)) return ensureManifestLoaded(poetId, opts);
    const targets = [];
    Array.from(uidIterable || []).forEach(uid => {
      const parsed = parsePoetUidParts(poetId, uid);
      if (parsed) targets.push(parsed);
    });
    if (!targets.length) return Promise.resolve(poet.manifest || []);
    return ensureManifestIndexLoaded(poetId).then(index => {
      if (!index) return poet.manifest || [];
      if (opts && opts.token !== undefined && opts.token !== state.routeToken) return poet.manifest || [];
      const seen = new Set();
      const matching = [];
      index.shards.forEach(s => {
        if (seen.has(s.id)) return;
        const hit = targets.some(
          t => genreAlias(s.genre) === t.genre && t.id >= Number(s.id_min) && t.id <= Number(s.id_max)
        );
        if (hit) {
          seen.add(s.id);
          matching.push(s);
        }
      });
      return ensureManifestShardsLoaded(poetId, matching, opts);
    });
  }

  function ensureManifestLoaded(poetId, opts) {
    const poet = state.poets[poetId];
    if (!poet) return Promise.reject(new Error(`Unknown poet: ${poetId}`));
    if (poet.manifestLoaded) return Promise.resolve(poet.manifest);
    return ensureManifestIndexLoaded(poetId).then(index => {
      if (!index) return poet.manifest || [];
      return ensureManifestShardsLoaded(poetId, index.shards, opts);
    });
  }

  function ensureAllManifestsLoaded() {
    return Promise.all(POET_ORDER.map(id => ensureManifestLoaded(id)));
  }

  function ensureWorkLoaded(poetId, uid) {
    const poet = state.poets[poetId];
    if (!poet) return Promise.reject(new Error(`Unknown poet: ${poetId}`));
    if (poet.data && poet.data[uid]) return Promise.resolve(poet.data[uid]);

    const lookup = (poet.manifestByUid && poet.manifestByUid.has(uid))
      ? Promise.resolve(poet.manifest || [])
      : ensureManifestForUids(poetId, [uid]);
    return lookup.then(manifest => {
      if (poet.data && poet.data[uid]) return poet.data[uid];
      const item = (manifest || []).find(m => m.uid === uid);
      if (!item) throw new Error(`Unknown work ${poetId}:${uid}`);
      const url = item.chunk || item.data_url;
      if (!url) throw new Error(`No chunk URL for ${poetId}:${uid}`);
      const promiseKey = `work:${poetId}:${uid}`;
      if (state.loadingPromises[promiseKey]) return state.loadingPromises[promiseKey];

      let p;
      const isJsChunk = item.chunk_type === 'js' || (!item.chunk && item.data_url && /\.js(\?|$)/.test(item.data_url)) || (item.chunk && /\.js(\?|$)/.test(item.chunk));
      if (isJsChunk) {
        p = new Promise((resolve, reject) => {
          const existing = window.SAAMI_DATA && window.SAAMI_DATA[uid];
          if (existing) {
            delete state.loadingPromises[promiseKey];
            poet.data[uid] = existing;
            resolve(existing);
            return;
          }
          const script = document.createElement('script');
          script.src = url;
          script.async = true;
          script.dataset.siteChunk = `${poetId}:${uid}`;
          script.onload = () => {
            delete state.loadingPromises[promiseKey];
            delete state.poetWordIndex[poetId];
            const rec = window.SAAMI_DATA && window.SAAMI_DATA[uid];
            if (rec) {
              poet.data[uid] = rec;
              resolve(rec);
            } else {
              reject(new Error(`Chunk loaded without expected UID: ${uid}`));
            }
          };
          script.onerror = () => {
            delete state.loadingPromises[promiseKey];
            script.remove();
            reject(new Error(`Failed to load ${url}`));
          };
          document.head.appendChild(script);
        });
      } else {
        p = fetch(url, { cache: 'no-cache' })
          .then(response => {
            if (!response.ok) throw new Error(`HTTP ${response.status} while loading ${url}`);
            return response.json();
          })
          .then(record => {
            if (!record || typeof record !== 'object') throw new Error(`Invalid work chunk: ${uid}`);
            delete state.loadingPromises[promiseKey];
            poet.data[uid] = record;
            delete state.poetWordIndex[poetId];
            return record;
          })
          .catch(err => {
            delete state.loadingPromises[promiseKey];
            throw err;
          });
      }
      state.loadingPromises[promiseKey] = p;
      return p;
    });
  }

  // Compatibility wrapper kept for any inline/debug callers.
  function ensurePoetDataLoaded(poetId) {
    return ensureManifestLoaded(poetId).then(() => state.poets[poetId].data || {});
  }

  function showRouteError(message) {
    const html = `
      <div class="site-message-card site-error-card" role="alert" aria-live="assertive">
        <div class="site-message-icon" aria-hidden="true">⚠️</div>
        <h3>डेटा लोड नहीं हो सका</h3>
        <p>${escapeHTML(message || 'कृपया कनेक्शन जांचकर पुनः प्रयास करें।')}</p>
        <button type="button" class="welcome-cta small-cta" id="route-retry-btn">पुनः प्रयास करें</button>
      </div>
    `;
    if (state.currentRouteType === 'library' && el.libraryPageContent) {
      el.libraryPageContent.innerHTML = html;
    } else {
      hideAllMainViews();
      if (el.genreBrowseView) {
        el.genreBrowseView.style.display = 'block';
        el.genreBrowseView.innerHTML = html;
      }
    }
    const retry = document.getElementById('route-retry-btn');
    if (retry) {
      retry.addEventListener('click', () => handleRoute());
      focusElement(retry);
    }
  }

  function buildCompositionRecord(rec, compIndex) {
    const comps = rec && rec.compositions;
    if (Array.isArray(comps) && comps.length > 0) {
      // Composition routes use the 1-based TOC index (array position), not the
      // source ``order`` field (which may be non-contiguous across sections).
      const comp = comps[Number(compIndex) - 1];
      if (!comp) return null;
      const hiLineTrans = comp.hindi_line_translations || [];
      const enLineTrans = comp.english_line_translations || [];
      return Object.assign({}, rec, comp, {
        uid: rec.uid,
        id: rec.id,
        genre: rec.genre,
        genre_label: rec.genre_label,
        poet: rec.poet,
        poet_name: rec.poet_name,
        theme: rec.theme || '',
        theme_en: rec.theme_en || '',
        title: comp.title || rec.title,
        lines: comp.lines || [],
        hindi_gloss: comp.hindi_gloss || [],
        english_gloss: comp.english_gloss || [],
        hindi_line_translations: hiLineTrans,
        english_line_translations: enLineTrans,
        hindi_translation: hiLineTrans.join('\n'),
        english_translation: enLineTrans.join('\n'),
        translation_hindi: hiLineTrans.join('\n'),
        translation_english: enLineTrans.join('\n'),
        commentary: comp.commentary || '',
        notes: comp.notes || [],
        variants: comp.variants || []
      });
    }
    if (Array.isArray(rec && rec.sloka_cards) && rec.sloka_cards.length > 0) {
      const cards = rec.sloka_cards;
      // Sloka route indices follow TOC order; source sloka numbers may have gaps.
      const card = cards[Number(compIndex) - 1];
      if (!card) return null;
      const idxs = Array.isArray(card.line_indices) ? card.line_indices : [];
      const pick = arr => idxs.map(i => (Array.isArray(arr) && arr[i] !== undefined) ? arr[i] : '');
      const newLines = pick(rec.lines);
      const newCards = [Object.assign({}, card, { line_indices: idxs.map((_, i) => i) })];
      const hiText = card.full_hi || '';
      const enText = card.full_en || '';
      return Object.assign({}, rec, {
        lines: newLines,
        hindi_gloss: pick(rec.hindi_gloss),
        english_gloss: pick(rec.english_gloss),
        hindi_line_translations: pick(rec.hindi_line_translations),
        english_line_translations: pick(rec.english_line_translations),
        sloka_cards: newCards,
        title: card.title || `श्लोक ${card.sloka_num || compIndex}`,
        first_line: newLines[0] || rec.first_line || '',
        hindi_translation: hiText,
        english_translation: enText,
        translation_hindi: hiText,
        translation_english: enText,
        commentary: [card.explanation_hi || '', card.explanation_en || ''].filter(Boolean).join('\n\n'),
        notes: [],
        variants: []
      });
    }
    return null;
  }

  function displayRecord(poetId, item, data, options) {
    const opts = options || {};
    state.currentPoet = poetId;
    state.currentUid = item.uid;
    state.currentWorkItem = item;
    state.poetView = 'work';
    state.activeCompositionIndex = opts.compositionIndex || null;
    state.readAllMode = Boolean(opts.readAll);
    state.currentDisplayData = data;

    hideAllMainViews();
    if (el.libraryPageView) el.libraryPageView.style.display = 'none';
    if (el.hubView) el.hubView.style.display = 'none';
    if (el.poetWorkspace) el.poetWorkspace.style.display = 'flex';
    if (el.poemView) el.poemView.style.display = 'block';
    if (document.body && document.body.classList) document.body.classList.add('reader-active');

    const isCollection = isCollectionItem(item);
    if (isCollection) {
      if (state.sidebarMode !== 'collection' || state.collectionUid !== item.uid) {
        state.sidebarMode = 'collection';
        state.collectionUid = item.uid;
        state.searchQuery = '';
        const savedC = getSavedCollectionState(poetId, item.uid) || {};
        state.sidebarLimit = Math.max(COLLECTION_BATCH, Number(savedC.limit) || COLLECTION_BATCH);
        state.pendingSidebarScroll = Number(savedC.scrollTop) || 0;
      }
      state.currentFilter = item.genre;
      state.activeCompositionIndex = opts.compositionIndex || null;
      if (opts.compositionIndex && !(state.searchQuery || '').trim()) {
        const toc = Array.isArray(item.composition_toc) ? item.composition_toc : [];
        const tocIdx = toc.findIndex(t => Number(t.index) === Number(opts.compositionIndex));
        if (tocIdx >= state.sidebarLimit) {
          state.sidebarLimit = Math.ceil((tocIdx + 1) / COLLECTION_BATCH) * COLLECTION_BATCH;
        }
      }
    } else {
      state.sidebarMode = 'works';
      state.collectionUid = null;
      state.currentFilter = item.genre;
      state.activeCompositionIndex = null;
    }
    syncSidebarSearchUI(state.poets[poetId]);
    renderSidebarTabs(state.poets[poetId]);
    renderSidebarList({ scrollActive: Boolean(opts.compositionIndex) || state.sidebarMode === 'works' });

    renderPoemReader(data);

    const meta = POET_META[poetId] || {};
    const genreMeta = (meta.genres || []).find(g => g.id === item.genre);
    const genreLabel = genreMeta ? genreMeta.label : (item.genre_label || item.genre);

    const crumbs = [
      { label: meta.name || poetId, href: `#/${poetId}/` },
      { label: genreLabel, href: genreHash(poetId, item.genre) }
    ];
    if (opts.compositionIndex) {
      crumbs.push({ label: item.title, href: workHash(poetId, item) });
      crumbs.push({ label: data.title || `रचना ${opts.compositionIndex}`, href: null });
    } else if (isCollectionItem(item)) {
      crumbs.push({ label: opts.readAll ? `${item.title} (सम्पूर्ण संग्रह)` : item.title, href: null });
    } else {
      crumbs.push({ label: item.title, href: null });
    }
    setBreadcrumb(crumbs);

    recordRecent({
      poetId,
      uid: item.uid,
      genre: item.genre,
      id: item.id,
      compIndex: opts.compositionIndex || null,
      title: data.title || item.title,
      subtitle: `${genreLabel}${opts.compositionIndex ? ` • रचना ${opts.compositionIndex}` : ''}${opts.readAll ? ' • सम्पूर्ण संग्रह' : ''}`,
      poetName: meta.name || poetId
    });

    closeMobileSidebar();
    const routeParams = parseHash().params;
    const lineRaw = opts.line !== undefined ? opts.line : routeParams.get('line');
    const lineFocused = lineRaw ? focusReaderLine(lineRaw, { instant: true, fromRoute: true }) : false;
    if (!lineFocused) {
      const saveKey = currentReaderRouteKey();
      if (saveKey && Number(state.readerScrollMap[saveKey]) > 0) {
        restoreReaderScrollForCurrent();
      } else {
        window.scrollTo({ top: 0, behavior: smoothBehavior() });
      }
    }
    resetReaderToolbar();
  }

  function loadWork(uid, updateHash) {
    const poetId = state.currentPoet;
    const poet = state.poets[poetId];
    if (!poet) return;
    const item = findManifestItemByUid(poetId, uid);
    if (!item) return Promise.resolve();
    return ensureWorkLoaded(poetId, uid)
      .then(rec => {
        if (state.currentPoet !== poetId) return;
        displayRecord(poetId, item, rec, {});
        if (updateHash) window.location.hash = workHash(poetId, item);
      })
      .catch(err => showRouteError(err && err.message));
  }

  // Genre / collection browse
  function showGenreBrowse(poetId, genreId, params) {
    const poet = state.poets[poetId];
    if (!poet) return;
    const meta = poet.meta || {};
    const genres = Array.isArray(meta.genres) ? meta.genres : [];
    const wanted = normalizeGenre(genreId);
    const isAllWorks = wanted === 'all';
    const genreMeta = isAllWorks
      ? { id: 'all', label: 'सभी कार्य', desc: `${poet.name} के सभी कार्य — विधा चुनकर या सूची से पढ़ें।` }
      : (genres.find(g => g.id === genreId) || genres.find(g => genreAlias(g.id) === wanted) ||
        { id: genreId, label: genreId, desc: '' });
    const targetGenre = genreMeta.id;
    const items = isAllWorks
      ? (poet.manifest || []).slice()
      : (poet.manifest || []).filter(item => genreAlias(item.genre) === normalizeGenre(targetGenre));

    state.currentUid = null;
    state.currentWorkItem = null;
    state.activeCompositionIndex = null;
    state.poetView = 'genre';
    state.currentPoet = poetId;
    hideAllMainViews();
    if (!el.genreBrowseView) return;
    el.genreBrowseView.style.display = 'block';

    const header = `
      <div class="browse-header">
        <div class="browse-eyebrow">${escapeHTML(poet.name)} • ${isAllWorks ? 'सभी कार्य' : 'विधा'}</div>
        <h2>${escapeHTML(genreMeta.label)}</h2>
        <p class="browse-desc">${escapeHTML(genreMeta.desc || '')}</p>
        <div class="browse-stats">${items.length} कार्य • ${items.reduce((sum, it) => sum + (Number(it.composition_count) || 1), 0)} रचनाएं</div>
      </div>
      <div id="genre-work-list"></div>
    `;
    el.genreBrowseView.innerHTML = header;
    const listEl = document.getElementById('genre-work-list');

    let limit = 60;
    function renderItems() {
      const shown = items.slice(0, limit);
      listEl.innerHTML = `
        <div class="browse-list-grid">
          ${shown.map(item => {
            const compCount = Number(item.composition_count || 1);
            const hasToc = Array.isArray(item.composition_toc) && item.composition_toc.length > 1;
            const isColl = compCount > 1 || hasToc;
            const title = item.title || '';
            return `
              <a class="browse-item-card" href="${workHash(poetId, item)}">
                <div class="browse-item-top">
                  <span class="browse-item-index"># ${escapeHTML(String(item.id))}</span>
                  <span class="browse-item-badge">${escapeHTML(item.genre_label || genreMeta.label)}</span>
                  ${isColl ? `<span class="browse-item-badge collection-badge">${compCount > 1 ? compCount : item.composition_toc.length} रचनाएं • संग्रह</span>` : ''}
                </div>
                <div class="browse-item-title">${escapeHTML(title)}</div>
                <div class="browse-item-first">${escapeHTML(item.first_line || item.theme || '')}</div>
                <div class="browse-item-meta">
                  ${Number(item.line_count || 0)} पंक्तियाँ
                  ${item.raga ? ` • ${escapeHTML(item.raga)}` : ''}
                  ${item.scope ? ` • ${escapeHTML(item.scope)}` : ''}
                </div>
              </a>
            `;
          }).join('')}
        </div>
        ${items.length > limit ? `<div class="list-more-row"><button type="button" class="secondary-cta" id="genre-load-more">और दिखाएं (${items.length - limit} शेष)</button></div>` : ''}
      `;
      const more = document.getElementById('genre-load-more');
      if (more) {
        more.addEventListener('click', () => {
          limit += 60;
          renderItems();
        });
      }
    }
    renderItems();

    setBreadcrumb([
      { label: poet.name, href: `#/${poetId}/` },
      { label: genreMeta.label, href: null }
    ]);
    window.scrollTo({ top: 0, behavior: smoothBehavior() });
  }

  function showCollectionToc(poetId, item, params) {
    const poet = state.poets[poetId];
    if (!poet) return;
    const toc = Array.isArray(item.composition_toc) ? item.composition_toc : [];
    if (!toc.length) {
      loadWork(item.uid, false);
      return;
    }
    state.currentPoet = poetId;
    state.currentUid = item.uid;
    state.currentWorkItem = item;
    state.poetView = 'collection';
    state.activeCompositionIndex = null;
    state.readAllMode = false;
    if (state.sidebarMode !== 'collection' || state.collectionUid !== item.uid) {
      state.sidebarMode = 'collection';
      state.collectionUid = item.uid;
      state.searchQuery = '';
      const savedC = getSavedCollectionState(poetId, item.uid) || {};
      state.sidebarLimit = Math.max(COLLECTION_BATCH, Number(savedC.limit) || COLLECTION_BATCH);
      state.pendingSidebarScroll = Number(savedC.scrollTop) || 0;
      syncSidebarSearchUI(poet);
      renderSidebarTabs(poet);
      renderSidebarList();
    }
    hideAllMainViews();
    if (!el.genreBrowseView) return;
    el.genreBrowseView.style.display = 'block';

    const meta = poet.meta || {};
    const genreMeta = (meta.genres || []).find(g => g.id === item.genre);
    const genreLabel = genreMeta ? genreMeta.label : (item.genre_label || item.genre);
    const first = toc[0];
    const totalLines = toc.reduce((sum, t) => sum + Number(t.line_count || 0), 0);

    el.genreBrowseView.innerHTML = `
      <div class="browse-header collection-header">
        <div class="browse-eyebrow">${escapeHTML(poet.name)} • ${escapeHTML(genreLabel)} • संग्रह</div>
        <h2>${escapeHTML(item.title)}</h2>
        <p class="browse-desc">${escapeHTML(item.theme || item.theme_en || '')}</p>
        <div class="browse-stats">
          ${toc.length} रचनाएं • ${totalLines} पंक्तियाँ
          ${item.raga ? ` • ${escapeHTML(item.raga)}` : ''}
          ${item.scope ? ` • ${escapeHTML(item.scope)}` : ''}
        </div>
        <div class="browse-actions">
          <a class="welcome-cta small-cta" href="${compositionHash(poetId, item, first.index)}">
            <span>पहली रचना पढ़ें</span><span>→</span>
          </a>
          <a class="secondary-cta" href="${workReadAllHash(poetId, item)}">सम्पूर्ण संग्रह पढ़ें</a>
          <button type="button" class="secondary-cta" id="toc-copy-link-btn" title="संग्रह का स्थायी लिंक कॉपी करें">🔗 लिंक कॉपी</button>
          <button type="button" class="secondary-cta toc-bookmark-btn" id="toc-bookmark-btn" aria-pressed="false">☆ संग्रह सहेजें</button>
        </div>
      </div>
      <div class="toc-toolbar" id="toc-toolbar">
        <div class="toc-search-box">
          <input type="search" id="toc-search-input" class="sidebar-search-input" placeholder="इस संग्रह में शीर्षक, पंक्ति या क्रमांक से खोजें…" autocomplete="off" aria-label="इस संग्रह में खोजें">
        </div>
        <form class="toc-jump-form" id="toc-jump-form">
          <label class="toc-jump-label" for="toc-jump-input">क्रमांक</label>
          <input type="number" id="toc-jump-input" class="toc-jump-input" min="1" max="${toc.length}" inputmode="numeric" placeholder="1–${toc.length}" aria-label="रचना क्रमांक पर जाएं">
          <button type="submit" class="secondary-cta" id="toc-jump-btn">जाएं</button>
        </form>
      </div>
      <div class="toc-summary-row" id="toc-summary-row"></div>
      <div class="toc-list" id="collection-toc-list"></div>
    `;

    const listEl = document.getElementById('collection-toc-list');
    const summaryEl = document.getElementById('toc-summary-row');
    const input = document.getElementById('toc-search-input');
    let limit = 60;
    let currentQuery = '';
    if (state.tocSearchTimer) {
      clearTimeout(state.tocSearchTimer);
      state.tocSearchTimer = null;
    }

    function filteredToc() {
      const q = foldSearchText(currentQuery.trim());
      if (!q) return toc;
      return toc.filter(t => {
        return foldSearchText(t.title || '').includes(q) ||
          foldSearchText(t.first_line || '').includes(q) ||
          String(t.index) === q ||
          String(t.sloka_num || '') === q;
      });
    }

    function renderToc() {
      const filtered = filteredToc();
      const shown = filtered.slice(0, limit);
      if (summaryEl) {
        summaryEl.textContent = `कुल ${filtered.length} रचनाएं${filtered.length !== toc.length ? ` (${toc.length} में से)` : ''}`;
      }
      listEl.innerHTML = shown.length ? `
        <div class="toc-rows">
          ${shown.map(t => `
            <a class="toc-row" href="${compositionHash(poetId, item, t.index)}" data-toc-index="${escapeHTML(String(t.index))}">
              <span class="toc-index"># ${escapeHTML(String(t.index))}</span>
              <span class="toc-main">
                <span class="toc-title">${escapeHTML(t.title || `रचना ${t.index}`)}</span>
                <span class="toc-firstline">${escapeHTML(t.first_line || '')}</span>
              </span>
              <span class="toc-meta">
                <span class="toc-meta-lines">${Number(t.line_count || 0)} पंक्तियाँ</span>
                ${t.note_count ? ` <span class="toc-badge toc-note-badge">${Number(t.note_count)} टिप्पणी</span>` : ''}
                ${t.variant_count ? ` <span class="toc-badge toc-variant-badge">${Number(t.variant_count)} पाठांतर</span>` : ''}
              </span>
            </a>
          `).join('')}
        </div>
        ${filtered.length > limit ? `<div class="list-more-row"><button type="button" class="secondary-cta" id="toc-load-more">और दिखाएं (${filtered.length - limit} शेष)</button></div>` : ''}
      ` : `<div class="empty-state">कोई रचना नहीं मिली।</div>`;
      const more = document.getElementById('toc-load-more');
      if (more) {
        setElementEventAction(more, 'click', 'onclick', () => {
          limit += 60;
          renderToc();
        });
      }
    }

    if (input) {
      setElementEventAction(input, 'input', 'oninput', () => {
        if (state.tocSearchTimer) {
          clearTimeout(state.tocSearchTimer);
          state.tocSearchTimer = null;
        }
        const nextValue = String(input.value || '');
        if (!nextValue.trim()) {
          currentQuery = '';
          limit = 60;
          renderToc();
          return;
        }
        state.tocSearchTimer = setTimeout(() => {
          state.tocSearchTimer = null;
          const liveInput = document.getElementById('toc-search-input');
          if (liveInput !== input) return;
          currentQuery = nextValue;
          limit = 60;
          renderToc();
        }, TOC_SEARCH_DEBOUNCE);
      });
    }

    const tocCopyBtn = document.getElementById('toc-copy-link-btn');
    if (tocCopyBtn) {
      setElementEventAction(tocCopyBtn, 'click', 'onclick', () => {
        const base = String(window.location.href || '').split('#')[0];
        copyTextToClipboard(`${base}${workHash(poetId, item)}`, 'संग्रह का स्थायी लिंक कॉपी हो गया!');
      });
    }
    const tocBookmarkBtn = document.getElementById('toc-bookmark-btn');
    if (tocBookmarkBtn) {
      setElementEventAction(tocBookmarkBtn, 'click', 'onclick', () => {
        toggleBookmark(item.uid);
        updateTocBookmarkButton();
      });
    }
    updateTocBookmarkButton();

    const jumpForm = document.getElementById('toc-jump-form');
    const jumpInput = document.getElementById('toc-jump-input');
    if (jumpForm) {
      setElementEventAction(jumpForm, 'submit', 'onsubmit', (e) => {
        if (e && typeof e.preventDefault === 'function') e.preventDefault();
        const raw = jumpInput ? String(jumpInput.value || '').trim() : '';
        const value = parseInt(raw, 10);
        if (!Number.isFinite(value) || value < 1 || value > toc.length) {
          showToast(`कृपया 1 से ${toc.length} के बीच क्रमांक दर्ज करें`);
          return;
        }
        const entry = toc.find(t => Number(t.index) === value) || toc[value - 1];
        if (!entry) {
          showToast(`रचना क्रमांक ${value} नहीं मिला`);
          return;
        }
        if (jumpInput) jumpInput.value = '';
        window.location.hash = compositionHash(poetId, item, entry.index);
      });
    }

    renderToc();

    setBreadcrumb([
      { label: poet.name, href: `#/${poetId}/` },
      { label: genreLabel, href: genreHash(poetId, item.genre) },
      { label: item.title, href: null }
    ]);
    window.scrollTo({ top: 0, behavior: smoothBehavior() });
  }

  // Library pages (search / bookmarks / recent)
  function normalizeSearchScope(scope) {
    const value = String(scope || 'all').toLowerCase();
    return SEARCH_SCOPES.includes(value) ? value : 'all';
  }

  function tokenizeSearchQuery(query) {
    return foldSearchText(String(query || ''))
      .split(/\s+/)
      .map(term => term.trim())
      .filter(Boolean);
  }

  function highlightMatch(text, query) {
    const raw = String(text || '');
    const terms = Array.isArray(query)
      ? query.map(term => foldSearchText(term)).filter(Boolean)
      : tokenizeSearchQuery(query);
    if (!terms.length) return escapeHTML(raw);

    const foldedChars = [];
    const originMap = [];
    for (let i = 0; i < raw.length; i += 1) {
      const foldedChar = foldSearchText(raw[i]);
      for (let j = 0; j < foldedChar.length; j += 1) {
        foldedChars.push(foldedChar[j]);
        originMap.push(i);
      }
    }
    const folded = foldedChars.join('');
    if (!folded) return escapeHTML(raw);

    const ranges = [];
    terms.forEach(term => {
      if (!term) return;
      let from = 0;
      while (from <= folded.length - term.length) {
        const at = folded.indexOf(term, from);
        if (at < 0) break;
        const startOrig = originMap[at];
        const endOrig = originMap[at + term.length - 1] + 1;
        ranges.push([startOrig, endOrig]);
        from = at + Math.max(1, term.length);
      }
    });
    if (!ranges.length) return escapeHTML(raw);

    ranges.sort((a, b) => a[0] - b[0] || b[1] - a[1]);
    const merged = [];
    ranges.forEach(range => {
      const last = merged[merged.length - 1];
      if (last && range[0] <= last[1]) last[1] = Math.max(last[1], range[1]);
      else merged.push(range.slice());
    });

    let out = '';
    let pos = 0;
    merged.forEach(([start, end]) => {
      if (start > pos) out += escapeHTML(raw.slice(pos, start));
      out += `<mark>${escapeHTML(raw.slice(start, end))}</mark>`;
      pos = end;
    });
    if (pos < raw.length) out += escapeHTML(raw.slice(pos));
    return out;
  }

  function makeSearchSnippet(text, terms) {
    const clean = String(text || '').replace(/\s+/g, ' ').trim();
    if (!clean) return '';
    if (clean.length <= 190) return clean;
    const folded = foldSearchText(clean);
    let matchIndex = -1;
    terms.forEach(term => {
      if (!term) return;
      const at = folded.indexOf(term);
      if (at >= 0 && (matchIndex < 0 || at < matchIndex)) matchIndex = at;
    });
    let start = matchIndex >= 0 ? Math.max(0, matchIndex - 70) : 0;
    let end = matchIndex >= 0 ? Math.min(clean.length, matchIndex + 120) : Math.min(clean.length, 190);
    if (start > 0) {
      const nextSpace = clean.indexOf(' ', start);
      if (nextSpace >= 0 && nextSpace < matchIndex) start = nextSpace + 1;
    }
    if (end < clean.length) {
      const prevSpace = clean.lastIndexOf(' ', end);
      if (prevSpace > matchIndex + 30) end = prevSpace;
    }
    const snippet = clean.slice(start, end).trim();
    return `${start > 0 ? '… ' : ''}${snippet}${end < clean.length ? ' …' : ''}`;
  }

  function getSearchIndexUrl(poetId) {
    const searchMeta = catalog && catalog.search;
    const entry = searchMeta && searchMeta.poets && searchMeta.poets[poetId];
    return entry && entry.url ? String(entry.url) : '';
  }

  function getStotraSearchIndexUrl() {
    const searchMeta = catalog && catalog.search;
    return searchMeta && searchMeta.stotras && searchMeta.stotras.url
      ? String(searchMeta.stotras.url)
      : '';
  }

  function ensurePoetSearchShardIndexLoaded(poetId) {
    if (state.searchShardIndexes[poetId]) return Promise.resolve(state.searchShardIndexes[poetId]);
    const url = getSearchIndexUrl(poetId);
    if (!url) return Promise.reject(new Error(`खोज सूचकांक उपलब्ध नहीं: ${poetId}`));
    const key = `search-index:${poetId}`;
    if (state.loadingPromises[key]) return state.loadingPromises[key];
    const promise = fetch(url, { cache: 'no-cache' })
      .then(response => {
        if (!response.ok) throw new Error(`HTTP ${response.status} while loading ${url}`);
        return response.json();
      })
      .then(doc => {
        delete state.loadingPromises[key];
        if (doc && Array.isArray(doc.entries)) {
          // Legacy flat poet search index.
          state.searchIndexes[poetId] = doc;
          return null;
        }
        if (doc && doc.kind === 'poet_search_index_shards' && Array.isArray(doc.shards)) {
          state.searchShardIndexes[poetId] = doc;
          if (!state.searchShardsLoadedByPoet[poetId]) state.searchShardsLoadedByPoet[poetId] = new Set();
          return doc;
        }
        throw new Error(`Invalid search index: ${poetId}`);
      })
      .catch(err => {
        delete state.loadingPromises[key];
        throw err;
      });
    state.loadingPromises[key] = promise;
    return promise;
  }

  function ensurePoetSearchIndexLoaded(poetId, opts) {
    const options = opts || {};
    const genreFilter = options.genre ? genreAlias(options.genre) : '';
    const token = options.token;
    const onProgress = typeof options.onProgress === 'function' ? options.onProgress : null;
    if (state.searchIndexes[poetId]) return Promise.resolve(state.searchIndexes[poetId]);
    if (!isShardedSearchPoet(poetId)) {
      const url = getSearchIndexUrl(poetId);
      if (!url) return Promise.reject(new Error(`खोज सूचकांक उपलब्ध नहीं: ${poetId}`));
      const key = `search:${poetId}`;
      if (state.loadingPromises[key]) return state.loadingPromises[key];
      const promise = fetch(url, { cache: 'no-cache' })
        .then(response => {
          if (!response.ok) throw new Error(`HTTP ${response.status} while loading ${url}`);
          return response.json();
        })
        .then(doc => {
          if (!doc || !Array.isArray(doc.entries)) throw new Error(`Invalid search index: ${poetId}`);
          state.searchIndexes[poetId] = doc;
          delete state.loadingPromises[key];
          return doc;
        })
        .catch(err => {
          delete state.loadingPromises[key];
          throw err;
        });
      state.loadingPromises[key] = promise;
      return promise;
    }

    return ensurePoetSearchShardIndexLoaded(poetId).then(index => {
      if (!index) return state.searchIndexes[poetId];
      if (token !== undefined && token !== state.routeToken) return null;
      const targetShards = genreFilter
        ? index.shards.filter(s => genreAlias(s.genre) === genreFilter)
        : index.shards;
      const loadedSet = state.searchShardsLoadedByPoet[poetId];
      const mergedEntries = [];
      let done = 0;
      const total = targetShards.length;
      let chain = Promise.resolve();
      targetShards.forEach(meta => {
        chain = chain.then(() => {
          if (token !== undefined && token !== state.routeToken) return null;
          const cacheKey = `${poetId}:${meta.id}:${meta.version || ''}`;
          if (state.searchShardCache[cacheKey]) {
            mergedEntries.push(...state.searchShardCache[cacheKey].entries);
            done += 1;
            if (onProgress) onProgress(done, total, meta);
            return state.searchShardCache[cacheKey];
          }
          const pKey = `search-shard:${cacheKey}`;
          if (!state.loadingPromises[pKey]) {
            state.loadingPromises[pKey] = fetch(meta.url, { cache: 'no-cache' })
              .then(response => {
                if (!response.ok) throw new Error(`HTTP ${response.status} while loading ${meta.url}`);
                return response.json();
              })
              .then(doc => {
                delete state.loadingPromises[pKey];
                if (!doc || !Array.isArray(doc.entries)) {
                  throw new Error(`Invalid search shard: ${poetId}:${meta.id}`);
                }
                state.searchShardCache[cacheKey] = doc;
                loadedSet.add(meta.id);
                return doc;
              })
              .catch(err => {
                delete state.loadingPromises[pKey];
                throw err;
              });
          }
          return state.loadingPromises[pKey].then(doc => {
            mergedEntries.push(...doc.entries);
            done += 1;
            if (onProgress) onProgress(done, total, meta);
            return doc;
          });
        });
      });
      return chain.then(() => {
        if (token !== undefined && token !== state.routeToken) return null;
        const synthetic = {
          schema_version: index.schema_version || 1,
          kind: 'poet_search_index',
          poet: poetId,
          counts: { entries: mergedEntries.length },
          entries: mergedEntries
        };
        if (index.shards.every(s => loadedSet.has(s.id))) {
          const allEntries = [];
          index.shards.forEach(s => {
            const c = state.searchShardCache[`${poetId}:${s.id}:${s.version || ''}`];
            if (c && Array.isArray(c.entries)) allEntries.push(...c.entries);
          });
          state.searchIndexes[poetId] = {
            schema_version: index.schema_version || 1,
            kind: 'poet_search_index',
            poet: poetId,
            counts: index.counts || { entries: allEntries.length },
            entries: allEntries
          };
        }
        return synthetic;
      });
    });
  }

  function ensureStotraSearchIndexLoaded() {
    if (state.stotraSearchIndex) return Promise.resolve(state.stotraSearchIndex);
    const url = getStotraSearchIndexUrl();
    if (!url) return Promise.reject(new Error('स्तोत्र खोज सूचकांक उपलब्ध नहीं'));
    const key = 'search:stotras';
    if (state.loadingPromises[key]) return state.loadingPromises[key];
    const promise = fetch(url, { cache: 'no-cache' })
      .then(response => {
        if (!response.ok) throw new Error(`HTTP ${response.status} while loading ${url}`);
        return response.json();
      })
      .then(doc => {
        if (!doc || !Array.isArray(doc.entries)) throw new Error('Invalid stotra search index');
        state.stotraSearchIndex = doc;
        delete state.loadingPromises[key];
        return doc;
      })
      .catch(err => {
        delete state.loadingPromises[key];
        throw err;
      });
    state.loadingPromises[key] = promise;
    return promise;
  }

  function getCompositionTocTitle(item, comp) {
    if (comp === null || comp === undefined || comp === '') return '';
    const toc = Array.isArray(item.composition_toc) ? item.composition_toc : [];
    const found = toc.find(entry => Number(entry.index) === Number(comp));
    return (found && found.title) || `रचना ${comp}`;
  }

  function getSelectedSearchFields(entry, scope) {
    const keys = scope === 'all' ? SEARCH_FIELD_ORDER : [scope];
    return keys
      .filter(key => typeof entry[key] === 'string' && entry[key].trim())
      .map(key => ({ key, label: SEARCH_FIELD_LABELS[key] || key, text: entry[key] }));
  }

  function buildExtraMetaSnippet(metaFields, shownText, terms) {
    const shownFolded = foldSearchText(shownText);
    const missingTerms = terms.filter(term => !shownFolded.includes(term));
    if (!missingTerms.length) return null;
    const extraField = metaFields.find(field => {
      if (!field.text) return false;
      const folded = foldSearchText(field.text);
      return missingTerms.some(term => folded.includes(term));
    });
    if (!extraField) return null;
    return {
      label: extraField.label,
      text: makeSearchSnippet(extraField.text, missingTerms)
    };
  }

  function evaluatePoetSearchEntry(poetId, item, entry, terms, scope) {
    const compIndex = entry.comp !== null && entry.comp !== undefined ? Number(entry.comp) : null;
    const compTitle = getCompositionTocTitle(item, compIndex);
    const metaFields = [
      { key: 'title', label: 'शीर्षक', text: item.title || '' },
      { key: 'comp_title', label: 'रचना शीर्षक', text: compTitle || '' },
      { key: 'first_line', label: 'प्रथम पंक्ति', text: item.first_line || '' },
      { key: 'theme', label: 'विषय', text: item.theme || '' },
      { key: 'theme_en', label: 'Theme', text: item.theme_en || '' },
      {
        key: 'attribution',
        label: 'श्रेय',
        text: [item.attribution_author, item.attribution_label].filter(Boolean).join(' ')
      },
      {
        key: 'identity',
        label: 'विवरण',
        text: [item.genre_label, item.genre, item.uid, item.id].filter(value => value !== null && value !== undefined).join(' ')
      }
    ];
    const metaFolded = metaFields.map(field => foldSearchText(field.text));
    const allMetaFolded = metaFolded.join('\n');
    const workMetaFolded = metaFolded.filter((_, index) => index !== 1).join('\n');
    const metaHasAll = terms.every(term => allMetaFolded.includes(term));
    const workMetaAll = terms.every(term => workMetaFolded.includes(term));
    const missingTerms = metaHasAll ? [] : terms.filter(term => !allMetaFolded.includes(term));

    const hitFields = [];
    let remaining = missingTerms.slice();
    if (remaining.length) {
      const selectedFields = getSelectedSearchFields(entry, scope);
      for (const field of selectedFields) {
        if (!remaining.length) break;
        const folded = foldSearchText(field.text);
        const found = remaining.filter(term => folded.includes(term));
        if (found.length) {
          hitFields.push({ key: field.key, label: field.label, text: field.text, found });
          remaining = remaining.filter(term => !found.includes(term));
        }
      }
      if (remaining.length) return null;
    }

    let rank = 12;
    let snippetField = '';
    let snippetText = '';
    if (hitFields.length) {
      const chosen = hitFields.find(field => field.found.some(term => missingTerms.includes(term))) || hitFields[0];
      rank = SEARCH_FIELD_RANK[chosen.key] || 50;
      snippetField = chosen.label;
      snippetText = makeSearchSnippet(chosen.text, terms);
    } else {
      const hasTitle = metaFolded[0].length > 0 && terms.some(term => metaFolded[0].includes(term));
      const hasCompTitle = metaFolded[1].length > 0 && terms.some(term => metaFolded[1].includes(term));
      const hasFirstLine = metaFolded[2].length > 0 && terms.some(term => metaFolded[2].includes(term));
      const hasTheme = (metaFolded[3].length > 0 && terms.some(term => metaFolded[3].includes(term))) ||
        (metaFolded[4].length > 0 && terms.some(term => metaFolded[4].includes(term)));
      if (hasTitle || hasCompTitle) rank = 0;
      else if (hasFirstLine) rank = 5;
      else if (hasTheme) rank = 8;
      else rank = 12;
    }

    const metaOnly = hitFields.length === 0;
    const workLevelMetaOnly = metaOnly && compIndex !== null && workMetaAll;
    const shownCompTitle = workLevelMetaOnly ? '' : compTitle;
    const shownText = [
      item.title || '',
      shownCompTitle,
      item.first_line || '',
      item.theme || '',
      snippetText || ''
    ].join('\n');
    const extraSnippet = buildExtraMetaSnippet(metaFields, shownText, terms);

    return {
      kind: 'hit',
      poetId,
      item,
      entry,
      compIndex: workLevelMetaOnly ? null : compIndex,
      compTitle: shownCompTitle,
      href: workLevelMetaOnly
        ? workHash(poetId, item)
        : (compIndex !== null && compIndex > 0
            ? compositionHash(poetId, item, compIndex)
            : workHash(poetId, item)),
      title: item.title || '',
      firstLine: item.first_line || '',
      theme: item.theme || '',
      snippetField,
      snippetText,
      metaOnly,
      metaSnippetField: extraSnippet ? extraSnippet.label : '',
      metaSnippetText: extraSnippet ? extraSnippet.text : '',
      rank,
      order: 0
    };
  }

  function evaluateStotraSearchEntry(entry, terms, scope) {
    const metaFields = [
      { key: 'title', label: 'शीर्षक', text: entry.title || '' },
      { key: 'stotra', label: 'स्तोत्र', text: entry.stotra_title || '' },
      { key: 'theme', label: 'विषय', text: entry.theme || '' },
      { key: 'section', label: 'खण्ड', text: [entry.section, entry.data_section].filter(Boolean).join(' ') },
      {
        key: 'identity',
        label: 'विवरण',
        text: [entry.stotra, entry.verse, `श्लोक ${entry.verse}`].filter(value => value !== null && value !== undefined).join(' ')
      }
    ];
    const metaFolded = metaFields.map(field => foldSearchText(field.text));
    const allMetaFolded = metaFolded.join('\n');
    const metaHasAll = terms.every(term => allMetaFolded.includes(term));
    const missingTerms = metaHasAll ? [] : terms.filter(term => !allMetaFolded.includes(term));

    const hitFields = [];
    let remaining = missingTerms.slice();
    if (remaining.length) {
      const selectedFields = getSelectedSearchFields(entry, scope);
      for (const field of selectedFields) {
        if (!remaining.length) break;
        const folded = foldSearchText(field.text);
        const found = remaining.filter(term => folded.includes(term));
        if (found.length) {
          hitFields.push({ key: field.key, label: field.label, text: field.text, found });
          remaining = remaining.filter(term => !found.includes(term));
        }
      }
      if (remaining.length) return null;
    }

    let rank = 12;
    let snippetField = '';
    let snippetText = '';
    if (hitFields.length) {
      const chosen = hitFields.find(field => field.found.some(term => missingTerms.includes(term))) || hitFields[0];
      rank = SEARCH_FIELD_RANK[chosen.key] || 50;
      snippetField = chosen.label;
      snippetText = makeSearchSnippet(chosen.text, terms);
    } else {
      const hasTitle = metaFolded[0].length > 0 && terms.some(term => metaFolded[0].includes(term));
      const hasStotra = metaFolded[1].length > 0 && terms.some(term => metaFolded[1].includes(term));
      const hasTheme = metaFolded[2].length > 0 && terms.some(term => metaFolded[2].includes(term));
      const hasSection = metaFolded[3].length > 0 && terms.some(term => metaFolded[3].includes(term));
      if (hasTitle || hasStotra) rank = 2;
      else if (hasTheme) rank = 8;
      else if (hasSection) rank = 10;
      else rank = 12;
    }

    const shownText = [
      entry.title || '',
      entry.stotra_title || '',
      entry.theme || '',
      entry.section || '',
      entry.data_section || '',
      snippetText || ''
    ].join('\n');
    const extraSnippet = buildExtraMetaSnippet(metaFields, shownText, terms);

    return {
      kind: 'stotra-hit',
      entry,
      href: entry.url || '',
      title: entry.title || `श्लोक ${entry.verse}`,
      stotraTitle: entry.stotra_title || entry.stotra || '',
      theme: entry.theme || '',
      section: entry.section || '',
      snippetField,
      snippetText,
      metaSnippetField: extraSnippet ? extraSnippet.label : '',
      metaSnippetText: extraSnippet ? extraSnippet.text : '',
      rank,
      order: 0
    };
  }

  function collectQuerySearchResults(terms, scope, filters, overrideSearchDocs) {
    const poetFilter = filters.poet || '';
    const genreFilter = filters.genre || '';
    const workFolded = foldSearchText(filters.work || '');
    const results = [];
    const seenWorkMeta = new Set();
    let order = 0;

    let poetIds;
    if (poetFilter === 'stotras') poetIds = [];
    else if (poetFilter) poetIds = POET_META[poetFilter] ? [poetFilter] : [];
    else poetIds = POET_ORDER;

    poetIds.forEach(poetId => {
      const doc = (overrideSearchDocs && overrideSearchDocs[poetId]) || state.searchIndexes[poetId];
      if (!doc || !Array.isArray(doc.entries)) return;
      const manifestMap = getManifestMap(poetId);
      if (!manifestMap) return;
      doc.entries.forEach(entry => {
        order += 1;
        if (genreFilter && genreAlias(entry.genre) !== genreAlias(genreFilter)) return;
        const item = manifestMap.get(entry.uid);
        if (!item) return;
        const compTitle = getCompositionTocTitle(item, entry.comp);
        if (workFolded) {
          const workHay = foldSearchText([
            item.uid,
            item.title,
            item.genre_label,
            item.genre,
            item.id,
            `${item.genre}-${item.id}`,
            compTitle
          ].filter(Boolean).join(' '));
          if (!workHay.includes(workFolded)) return;
        }
        const hit = evaluatePoetSearchEntry(poetId, item, entry, terms, scope);
        if (hit) {
          if (hit.metaOnly) {
            const workKey = `${poetId}:${entry.uid}`;
            if (seenWorkMeta.has(workKey)) return;
            seenWorkMeta.add(workKey);
          }
          hit.order = order;
          results.push(hit);
        }
      });
    });

    const includeStotras = (!poetFilter || poetFilter === 'stotras') && !genreFilter;
    if (includeStotras && state.stotraSearchIndex && Array.isArray(state.stotraSearchIndex.entries)) {
      state.stotraSearchIndex.entries.forEach(entry => {
        order += 1;
        if (workFolded) {
          const workHay = foldSearchText([
            entry.stotra,
            entry.stotra_title,
            entry.title,
            entry.verse
          ].filter(Boolean).join(' '));
          if (!workHay.includes(workFolded)) return;
        }
        const hit = evaluateStotraSearchEntry(entry, terms, scope);
        if (hit) {
          hit.order = order;
          results.push(hit);
        }
      });
    }

    results.sort((a, b) => (a.rank - b.rank) || (a.order - b.order));
    return results;
  }

  function collectFilteredWorkResults(filters) {
    const poetFilter = filters.poet || '';
    const genreFilter = filters.genre || '';
    const workFolded = foldSearchText(filters.work || '');
    const results = [];

    if (poetFilter === 'stotras') {
      if (genreFilter) return results;
      const stotras = (catalog && Array.isArray(catalog.stotras)) ? catalog.stotras : [];
      stotras.forEach((stotra, index) => {
        if (workFolded) {
          const hay = foldSearchText([stotra.id, stotra.title, stotra.subtitle, stotra.count_label].filter(Boolean).join(' '));
          if (!hay.includes(workFolded)) return;
        }
        results.push({ kind: 'stotra-work', stotra, order: index });
      });
      return results;
    }

    if (poetFilter && !POET_META[poetFilter]) return results;
    CATALOG_POETS.forEach(meta => {
      if (poetFilter && meta.id !== poetFilter) return;
      const items = (state.poets[meta.id] && state.poets[meta.id].manifest) || [];
      items.forEach(item => {
        if (genreFilter && genreAlias(item.genre) !== genreAlias(genreFilter)) return;
        if (workFolded) {
          const hay = foldSearchText([
            item.uid,
            item.title,
            item.genre_label,
            item.genre,
            item.id,
            `${item.genre}-${item.id}`
          ].filter(Boolean).join(' '));
          if (!hay.includes(workFolded)) return;
        }
        results.push({ kind: 'work', poetId: meta.id, item });
      });
    });
    return results;
  }

  function searchResultCard(poetId, item, q) {
    const meta = POET_META[poetId] || {};
    const isCollection = (Number(item.composition_count || 1) > 1) || (Array.isArray(item.composition_toc) && item.composition_toc.length > 1);
    const compLabel = isCollection
      ? `${Number(item.composition_count || 0) || (item.composition_toc || []).length} रचनाएं • संग्रह`
      : `${Number(item.line_count || 0)} पंक्तियाँ`;
    const genreLabel = item.genre_label || item.genre;
    return `
      <a class="search-result-card" href="${workHash(poetId, item)}">
        <div class="search-result-top">
          <span class="search-result-poet" style="color:${POET_COLOR[poetId] || 'var(--gold-primary)'};">${escapeHTML(meta.name || poetId)}</span>
          <span class="search-result-badge">${escapeHTML(genreLabel)}</span>
          <span class="search-result-badge">${escapeHTML(compLabel)}</span>
        </div>
        <div class="search-result-title">${highlightMatch(item.title || '', q)}</div>
        <div class="search-result-snippet">${highlightMatch(item.first_line || item.theme || '', q)}</div>
        ${item.theme ? `<div class="search-result-theme">${highlightMatch(item.theme, q)}</div>` : ''}
      </a>
    `;
  }

  function renderStotraWorkCard(entry) {
    const stotra = entry.stotra || {};
    return `
      <a class="search-result-card" href="${escapeHTML(stotra.url || '#/')}">
        <div class="search-result-top">
          <span class="search-result-poet">स्तोत्र</span>
          <span class="search-result-badge">${escapeHTML(stotra.count_label || '')}</span>
        </div>
        <div class="search-result-title">${escapeHTML(stotra.title || stotra.id || '')}</div>
        <div class="search-result-snippet">${escapeHTML(stotra.subtitle || '')}</div>
        <div class="search-result-theme">${escapeHTML(stotra.description || '')}</div>
      </a>
    `;
  }

  function renderSearchHitCard(entry, terms) {
    if (entry.kind === 'stotra-hit') {
      return `
        <a class="search-result-card" href="${escapeHTML(entry.href)}" data-search-kind="stotra">
          <div class="search-result-top">
            <span class="search-result-poet">स्तोत्र</span>
            <span class="search-result-badge">${escapeHTML(entry.stotraTitle)}</span>
            ${entry.section ? `<span class="search-result-badge">${escapeHTML(entry.section)}</span>` : ''}
            ${entry.snippetField ? `<span class="search-result-badge search-result-source">${escapeHTML(entry.snippetField)}</span>` : ''}
          </div>
          <div class="search-result-title">${highlightMatch(entry.title, terms)}</div>
          ${entry.theme ? `<div class="search-result-theme">${highlightMatch(entry.theme, terms)}</div>` : ''}
          ${entry.snippetText ? `<div class="search-result-snippet">${highlightMatch(entry.snippetText, terms)}</div>` : ''}
          ${entry.metaSnippetText ? `<div class="search-result-theme"><span class="search-result-field-label">${escapeHTML(entry.metaSnippetField)}</span> ${highlightMatch(entry.metaSnippetText, terms)}</div>` : ''}
        </a>
      `;
    }
    const meta = POET_META[entry.poetId] || {};
    const isCollection = entry.compIndex !== null && entry.compIndex !== undefined;
    return `
      <a class="search-result-card" href="${escapeHTML(entry.href)}" data-search-kind="poet">
        <div class="search-result-top">
          <span class="search-result-poet" style="color:${POET_COLOR[entry.poetId] || 'var(--gold-primary)'};">${escapeHTML(meta.name || entry.poetId)}</span>
          <span class="search-result-badge">${escapeHTML(entry.item.genre_label || entry.item.genre || '')}</span>
          ${isCollection ? `<span class="search-result-badge">रचना ${escapeHTML(String(entry.compIndex))}</span>` : ''}
          ${entry.snippetField ? `<span class="search-result-badge search-result-source">${escapeHTML(entry.snippetField)}</span>` : ''}
        </div>
        <div class="search-result-title">${highlightMatch(entry.title, terms)}</div>
        ${entry.compTitle && entry.compTitle !== entry.title ? `<div class="search-result-comp">${highlightMatch(entry.compTitle, terms)}</div>` : ''}
        <div class="search-result-snippet">${highlightMatch(entry.firstLine || entry.theme || '', terms)}</div>
        ${entry.theme ? `<div class="search-result-theme">${highlightMatch(entry.theme, terms)}</div>` : ''}
        ${entry.snippetText ? `<div class="search-result-snippet search-result-snippet-full"><span class="search-result-field-label">${escapeHTML(entry.snippetField)}</span> ${highlightMatch(entry.snippetText, terms)}</div>` : ''}
        ${entry.metaSnippetText ? `<div class="search-result-theme"><span class="search-result-field-label">${escapeHTML(entry.metaSnippetField)}</span> ${highlightMatch(entry.metaSnippetText, terms)}</div>` : ''}
      </a>
    `;
  }

  function showSearchPage(params, token) {
    const q = (params.get('q') || '').trim();
    const poetFilter = params.get('poet') || '';
    const genreFilter = params.get('genre') || '';
    const workFilter = (params.get('work') || '').trim();
    const scope = normalizeSearchScope(params.get('scope') || 'all');
    const terms = tokenizeSearchQuery(q);
    const hasQuery = terms.length > 0;

    state.currentRouteType = 'library';
    showLibraryPageShell(loadingStatusHtml('खोज तैयार हो रही है…'));
    setBreadcrumb([{ label: 'खोज', href: null }]);

    const hasCriteria = Boolean(hasQuery || poetFilter || genreFilter || workFilter);
    const requestedPoetIds = poetFilter === 'stotras'
      ? []
      : (poetFilter ? (POET_META[poetFilter] ? [poetFilter] : []) : POET_ORDER);
    const includeStotras = (!poetFilter || poetFilter === 'stotras') && !genreFilter;

    let loads = [];
    const loadedSearchDocs = {};
    const searchOpts = {
      genre: genreFilter,
      token,
      onProgress: (done, total) => {
        if (token !== state.routeToken) return;
        const msgEl = el.libraryPageContent && el.libraryPageContent.querySelector('.loading-status-text, p');
        if (msgEl && total > 1) msgEl.textContent = `खोज सूचकांक लोड हो रहा है… (${done}/${total})`;
      }
    };
    if (hasQuery) {
      requestedPoetIds.forEach(poetId => {
        loads.push(ensureManifestForGenre(poetId, genreFilter, { token }));
        loads.push(ensurePoetSearchIndexLoaded(poetId, searchOpts).then(doc => {
          if (doc) loadedSearchDocs[poetId] = doc;
        }));
      });
      if (includeStotras) loads.push(ensureStotraSearchIndexLoaded());
    } else if (hasCriteria && poetFilter !== 'stotras') {
      // Metadata-only filtering needs manifests (targeted by genre shard for sharded poets).
      requestedPoetIds.forEach(poetId => {
        loads.push(ensureManifestForGenre(poetId, genreFilter, { token }));
      });
    }

    return Promise.all(loads)
      .then(() => {
        if (token !== state.routeToken) return;

        const poetOptions = CATALOG_POETS.map(p => `
          <option value="${escapeHTML(p.id)}" ${p.id === poetFilter ? 'selected' : ''}>${escapeHTML(p.name)}</option>
        `).join('');
        const stotraCount = (catalog && Array.isArray(catalog.stotras)) ? catalog.stotras.length : 3;
        const stotraOption = `<option value="stotras" ${poetFilter === 'stotras' ? 'selected' : ''}>स्तोत्र (${stotraCount})</option>`;
        const genreMap = new Map();
        CATALOG_POETS.forEach(p => {
          (p.genres || []).forEach(g => {
            if (!genreMap.has(g.id)) genreMap.set(g.id, g.label);
          });
        });
        if (genreFilter && !genreMap.has(genreFilter)) genreMap.set(genreFilter, genreFilter);
        const genreOptions = Array.from(genreMap.entries()).map(([id, label]) => `
          <option value="${escapeHTML(id)}" ${id === genreFilter ? 'selected' : ''}>${escapeHTML(label)}</option>
        `).join('');
        const scopeOptions = SEARCH_SCOPES.map(value => `
          <option value="${escapeHTML(value)}" ${value === scope ? 'selected' : ''}>${escapeHTML(SEARCH_SCOPE_LABELS[value] || value)}</option>
        `).join('');

        const filters = { poet: poetFilter, genre: genreFilter, work: workFilter };
        const results = !hasCriteria
          ? []
          : (hasQuery
              ? collectQuerySearchResults(terms, scope, filters, loadedSearchDocs)
              : collectFilteredWorkResults(filters));
        state.searchResults = results;
        state.searchQueryTerms = terms;
        state.searchLimit = SEARCH_PAGE_SIZE;

        const resultsHtml = hasCriteria
          ? `<div id="search-results-area"></div>`
          : `<div id="search-results-area">
              <div class="empty-state search-empty-state">
                <div class="empty-icon">🔎</div>
                <h3>महाकोश में कुछ खोजें</h3>
                <p>शीर्षक, प्रथम पंक्ति, विषय, विधा, क्रमांक या पूर्ण-पाठ (मूल पंक्तियाँ, शब्दार्थ, अनुवाद, भाष्य एवं स्तोत्र) में खोजें।</p>
                <div class="suggested-queries">
                  ${['बेगमपुरा', 'साखी', 'माया', 'गिरधर', 'कबीर', 'फरीदा', 'गोविन्द'].map(s => `<a href="${buildSearchHash(s)}">${escapeHTML(s)}</a>`).join('')}
                </div>
              </div>
            </div>`;

        showLibraryPageShell(`
          <div class="library-page-header">
            <div class="browse-eyebrow">🔎 वैश्विक खोज</div>
            <h2>महाकोश में खोजें</h2>
            <p>पूर्ण-पाठ खोज अब उपलब्ध है — शीर्षक, प्रथम पंक्ति, विषय के साथ-साथ मूल पंक्तियाँ, शब्दार्थ, काव्यानुवाद, भाष्य एवं तीनों स्तोत्र भी खोजे जा सकते हैं।</p>
          </div>
          <form id="search-page-form" class="search-page-form" role="search">
            <input type="text" id="search-page-input" name="q" value="${escapeHTML(q)}" class="search-page-input" placeholder="रचना, पंक्ति, शब्दार्थ, अनुवाद, विषय या क्रमांक खोजें…" autocomplete="off">
            <select id="search-page-poet" name="poet" aria-label="कवि द्वारा फ़िल्टर">
              <option value="">सभी कवि</option>
              ${poetOptions}
              ${stotraOption}
            </select>
            <select id="search-page-genre" name="genre" aria-label="विधा द्वारा फ़िल्टर">
              <option value="">सभी विधाएं</option>
              ${genreOptions}
            </select>
            <input type="text" id="search-page-work" name="work" value="${escapeHTML(workFilter)}" class="search-page-input" placeholder="रचना UID / शीर्षक" autocomplete="off" aria-label="रचना द्वारा फ़िल्टर">
            <select id="search-page-scope" name="scope" aria-label="खोज क्षेत्र">
              ${scopeOptions}
            </select>
            <button type="submit" class="welcome-cta small-cta">खोजें</button>
          </form>
          <div class="search-suggestions-row">
            <span>सुझाव:</span>
            ${['बेगमपुरा', 'साखी', 'माया', 'गिरधर', 'गिरधर', 'फरीदा', 'कबीर', 'गोविन्द'].filter((s, i, arr) => arr.indexOf(s) === i).map(s => `<a href="${buildSearchHash(s)}">${escapeHTML(s)}</a>`).join('')}
          </div>
          ${resultsHtml}
        `);
        setBreadcrumb([{ label: 'खोज', href: null }]);

        const form = document.getElementById('search-page-form');
        if (form) {
          form.addEventListener('submit', ev => {
            ev.preventDefault();
            const nq = (document.getElementById('search-page-input') || {}).value || '';
            const np = (document.getElementById('search-page-poet') || {}).value || '';
            const ng = (document.getElementById('search-page-genre') || {}).value || '';
            const nw = (document.getElementById('search-page-work') || {}).value || '';
            const ns = (document.getElementById('search-page-scope') || {}).value || 'all';
            const hash = buildSearchHash(nq.trim(), np, ng, nw.trim(), ns);
            if (window.location.hash === hash) handleRoute();
            else window.location.hash = hash;
          });
        }

        const area = document.getElementById('search-results-area');
        if (!area || !hasCriteria) return;

        function renderResultsArea() {
          const shown = results.slice(0, state.searchLimit);
          if (!results.length) {
            area.innerHTML = `
              <div class="empty-state">
                <div class="empty-icon">🕊️</div>
                <h3>कोई परिणाम नहीं मिला</h3>
                <p>“${escapeHTML(q || workFilter || 'चयनित फ़िल्टर')}” से मेल खाती कोई रचना नहीं मिली। वर्तनी बदलकर, खोज क्षेत्र बदलकर या फ़िल्टर हटाकर पुनः प्रयास करें।</p>
              </div>
            `;
            return;
          }
          const summaryLabel = hasQuery ? `“${escapeHTML(q)}”` : 'चयनित फ़िल्टर';
          const scopeNote = hasQuery
            ? ` <span class="search-summary-note">• क्षेत्र: ${escapeHTML(SEARCH_SCOPE_LABELS[scope] || scope)}</span>`
            : '';
          area.innerHTML = `
            <div class="search-results-summary">
              ${summaryLabel} के लिए <strong>${results.length}</strong> परिणाम${scopeNote}
            </div>
            <div class="search-results-list">
              ${shown.map(entry => {
                if (entry.kind === 'hit' || entry.kind === 'stotra-hit') {
                  return renderSearchHitCard(entry, terms);
                }
                if (entry.kind === 'stotra-work') return renderStotraWorkCard(entry);
                return searchResultCard(entry.poetId, entry.item, '');
              }).join('')}
            </div>
            ${results.length > state.searchLimit ? `
              <div class="list-more-row">
                <button type="button" class="secondary-cta" id="search-load-more">और दिखाएं (${results.length - state.searchLimit} शेष)</button>
              </div>
            ` : ''}
          `;
          const more = document.getElementById('search-load-more');
          if (more) {
            more.addEventListener('click', () => {
              state.searchLimit += SEARCH_PAGE_SIZE;
              renderResultsArea();
            });
          }
        }
        renderResultsArea();
      })
      .catch(err => {
        if (token !== state.routeToken) return;
        showRouteError(err && err.message);
      });
  }

  function showBookmarksPage(token) {
    state.currentRouteType = 'library';
    showLibraryPageShell(loadingStatusHtml('पसंदीदा रचनाएं लोड हो रही हैं…'));
    setBreadcrumb([{ label: 'पसंदीदा', href: null }]);

    return Promise.all(POET_ORDER.map(id => ensureManifestForUids(id, state.bookmarks, { token })))
      .then(() => {
        if (token !== state.routeToken) return;
        const entries = [];
        state.bookmarks.forEach(uid => {
          POET_ORDER.forEach(poetId => {
            const item = findManifestItemByUid(poetId, uid);
            if (item) entries.push({ poetId, item });
          });
        });

        let bodyHtml;
        if (!entries.length) {
          bodyHtml = `
            <div class="empty-state">
              <div class="empty-icon">★</div>
              <h3>अभी कोई पसंदीदा नहीं</h3>
              <p>किसी भी रचना को खोलकर ★ बटन दबाएं; वह यहाँ सभी कवियों में एक स्थान पर दिखेगी।</p>
              <a class="welcome-cta small-cta" href="#/">महाकोश पर जाएं</a>
            </div>
          `;
        } else {
          const groups = {};
          entries.forEach(entry => {
            if (!groups[entry.poetId]) groups[entry.poetId] = [];
            groups[entry.poetId].push(entry.item);
          });
          bodyHtml = `<div class="search-results-summary"><strong>${entries.length}</strong> पसंदीदा रचनाएं</div>` +
            POET_ORDER.filter(id => groups[id]).map(poetId => {
              const meta = POET_META[poetId] || {};
              return `
                <section class="bookmark-group">
                  <h3 style="color:${POET_COLOR[poetId] || 'var(--gold-primary)'};">${escapeHTML(meta.name || poetId)}</h3>
                  ${groups[poetId].map(item => `
                    <div class="bookmark-row">
                      <a class="search-result-card bookmark-card-link" href="${workHash(poetId, item)}">
                        <div class="search-result-top">
                          <span class="search-result-badge">${escapeHTML(item.genre_label || item.genre)}</span>
                          <span class="search-result-badge">#${escapeHTML(String(item.id))}</span>
                        </div>
                        <div class="search-result-title">${escapeHTML(item.title || '')}</div>
                        <div class="search-result-snippet">${escapeHTML(item.first_line || item.theme || '')}</div>
                      </a>
                      <button type="button" class="secondary-cta bookmark-remove-btn" data-remove-uid="${escapeHTML(item.uid)}" title="पसंदीदा से हटाएं">✕ हटाएं</button>
                    </div>
                  `).join('')}
                </section>
              `;
            }).join('');
        }

        showLibraryPageShell(`
          <div class="library-page-header">
            <div class="browse-eyebrow">★ पसंदीदा</div>
            <h2>पसंदीदा रचनाएं</h2>
            <p>सभी कवियों की सहेजी हुई रचनाएं एक स्थान पर।</p>
          </div>
          ${bodyHtml}
        `);
        setBreadcrumb([{ label: 'पसंदीदा', href: null }]);

        document.querySelectorAll('[data-remove-uid]').forEach(btn => {
          btn.addEventListener('click', () => {
            const uid = btn.dataset.removeUid;
            if (state.bookmarks.has(uid)) {
              state.bookmarks.delete(uid);
              localStorage.setItem('mystic_bookmarks', JSON.stringify(Array.from(state.bookmarks)));
              showToast('पसंदीदा सूची से हटाया गया');
            }
            if (state.currentUid === uid) {
              const isBookmarked = state.bookmarks.has(uid);
              if (el.bookmarkToggleBtn) {
                el.bookmarkToggleBtn.textContent = isBookmarked ? '★' : '☆';
                el.bookmarkToggleBtn.style.color = isBookmarked ? 'var(--gold-primary)' : 'inherit';
              }
            }
            showBookmarksPage(state.routeToken);
          });
        });
      })
      .catch(err => {
        if (token !== state.routeToken) return;
        showRouteError(err && err.message);
      });
  }

  function showRecentPage() {
    state.currentRouteType = 'library';
    const entries = Array.isArray(state.recent) ? state.recent.slice() : [];
    let bodyHtml;
    if (!entries.length) {
      bodyHtml = `
        <div class="empty-state">
          <div class="empty-icon">🕘</div>
          <h3>अभी कोई हाल की रचना नहीं</h3>
          <p>जब भी आप कोई रचना पढ़ेंगे, वह यहाँ और मुख्य पृष्ठ की “पढ़ना जारी रखें” पंक्ति में दिखेगी।</p>
          <a class="welcome-cta small-cta" href="#/">महाकोश पर जाएं</a>
        </div>
      `;
    } else {
      bodyHtml = `
        <div class="recent-toolbar">
          <div class="search-results-summary"><strong>${entries.length}</strong> हाल की रचनाएं</div>
          <button type="button" class="secondary-cta" id="clear-recent-btn">इतिहास साफ़ करें</button>
        </div>
        <div class="recent-list">
          ${entries.map(entry => {
            const poet = state.poets[entry.poetId];
            const poetName = (poet && poet.name) || entry.poetName || entry.poetId || '';
            return `
              <a class="recent-row" href="${escapeHTML(recentHref(entry))}">
                <span class="recent-poet">${escapeHTML(poetName)}</span>
                <span class="recent-title">${escapeHTML(entry.title || entry.uid)}</span>
                <span class="recent-sub">${escapeHTML(entry.subtitle || '')}</span>
              </a>
            `;
          }).join('')}
        </div>
      `;
    }
    showLibraryPageShell(`
      <div class="library-page-header">
        <div class="browse-eyebrow">🕘 हाल की रचनाएं</div>
        <h2>पढ़ना जारी रखें</h2>
        <p>आपके द्वारा हाल में खोली गई रचनाएं (इस डिवाइस पर सुरक्षित)।</p>
      </div>
      ${bodyHtml}
    `);
    setBreadcrumb([{ label: 'हाल की रचनाएं', href: null }]);
    const clearBtn = document.getElementById('clear-recent-btn');
    if (clearBtn) {
      clearBtn.addEventListener('click', () => {
        state.recent = [];
        try { localStorage.removeItem(RECENT_KEY); } catch (_) { /* ignore */ }
        showRecentPage();
        showToast('हाल की रचनाओं का इतिहास साफ़ हो गया');
      });
    }
  }

  // Route handling
  function resolveValidFilter(poet, rawFilter) {
    if (!rawFilter || rawFilter === 'all') return 'all';
    if (rawFilter === 'bookmarks') return 'bookmarks';
    const genres = Array.isArray(poet.meta && poet.meta.genres) ? poet.meta.genres : [];
    const wanted = normalizeGenre(rawFilter);
    const found = genres.find(g => g.id === rawFilter) || genres.find(g => genreAlias(g.id) === wanted);
    return found ? found.id : 'all';
  }

  function showPoetLandingRoute(poetId, poet, params) {
    cancelSidebarScrollSave(true);
    if (state.sidebarMode === 'collection') saveSidebarState();
    state.sidebarMode = 'works';
    state.collectionUid = null;
    state.currentUid = null;
    state.currentWorkItem = null;
    state.activeCompositionIndex = null;
    state.jumpHighlightUid = null;
    state.poetView = 'landing';
    state.currentFilter = 'all';
    state.searchQuery = '';
    state.sidebarLimit = SIDEBAR_BATCH;
    state.pendingSidebarScroll = 0;

    const genreParam = params && params.get ? params.get('genre') : null;
    const qParam = params && params.get ? params.get('q') : null;
    const hasUrlState = genreParam !== null || qParam !== null;
    if (hasUrlState) {
      if (genreParam) state.currentFilter = resolveValidFilter(poet, genreParam);
      if (qParam) state.searchQuery = qParam;
    } else {
      const saved = getSavedWorksState(poetId);
      if (saved) {
        if (saved.filter) state.currentFilter = resolveValidFilter(poet, saved.filter);
        if (typeof saved.query === 'string') state.searchQuery = saved.query;
        state.sidebarLimit = Math.max(SIDEBAR_BATCH, Number(saved.limit) || SIDEBAR_BATCH);
        state.pendingSidebarScroll = Number(saved.scrollTop) || 0;
      }
    }
    syncSidebarSearchUI(poet);
    renderSidebarTabs(poet);
    renderSidebarList();
    showPoetWelcome();
  }

  async function handlePoetRoute(poetId, segs, params, token) {
    const poet = state.poets[poetId];
    if (!poet) { showHubView(); return; }
    const prevPoet = state.currentPoet;
    if (prevPoet && prevPoet !== poetId) {
      cancelSidebarScrollSave(true);
      saveSidebarState();
      state.sidebarMode = 'works';
      state.collectionUid = null;
      state.currentUid = null;
      state.currentWorkItem = null;
      state.activeCompositionIndex = null;
      state.poetView = null;
      state.pendingSidebarScroll = null;
    }
    state.currentPoet = poetId;
    showPoetWorkspace(poetId);

    if (!segs.length) {
      const genreParam = params && params.get ? params.get('genre') : null;
      const qParam = params && params.get ? params.get('q') : null;
      if (isShardedManifestPoet(poet) && !poet.manifestLoaded && !genreParam && !qParam) {
        // Landing route uses catalog.directory only (zero manifest/search fetches).
        cancelSidebarScrollSave(true);
        showPoetLandingRoute(poetId, poet, params);
        return;
      }
      try {
        if (isShardedManifestPoet(poet) && genreParam && !qParam) {
          await ensureManifestForGenre(poetId, genreParam, { token });
        } else {
          await ensureManifestLoaded(poetId, { token });
        }
      } catch (err) {
        if (token !== state.routeToken) return;
        showRouteError(err && err.message);
        return;
      }
      if (token !== state.routeToken) return;
      cancelSidebarScrollSave(true);
      showPoetLandingRoute(poetId, poet, params);
      return;
    }

    const first = segs[0];
    const workMatch = first.match(/^([a-zA-Z_]+)-(\d+)$/);
    if (!workMatch) {
      const wanted = normalizeGenre(first);
      const isAllWorks = wanted === 'all';
      try {
        if (isAllWorks) {
          if (isShardedManifestPoet(poet) && !poet.manifestLoaded && el.genreBrowseView) {
            hideAllMainViews();
            el.genreBrowseView.style.display = 'block';
            el.genreBrowseView.innerHTML = loadingStatusHtml('सभी विधाएँ लोड हो रही हैं…');
          }
          await ensureManifestLoaded(poetId, {
            token,
            onProgress: (done, total) => {
              if (token !== state.routeToken || !el.genreBrowseView) return;
              const p = el.genreBrowseView.querySelector('p');
              if (p && total > 1) p.textContent = `सभी विधाएँ लोड हो रही हैं… (${done}/${total})`;
            }
          });
        } else {
          await ensureManifestForGenre(poetId, wanted, { token });
        }
      } catch (err) {
        if (token !== state.routeToken) return;
        showRouteError(err && err.message);
        return;
      }
      if (token !== state.routeToken) return;
      cancelSidebarScrollSave(true);

      const genres = Array.isArray(poet.meta.genres) ? poet.meta.genres : [];
      const genreMeta = isAllWorks
        ? { id: 'all', label: 'सभी कार्य' }
        : (genres.find(g => g.id === first) || genres.find(g => genreAlias(g.id) === wanted) ||
          ((poet.manifest || []).some(item => genreAlias(item.genre) === wanted) ? { id: wanted } : null));
      if (!genreMeta) {
        showPoetLandingRoute(poetId, poet, new URLSearchParams());
        return;
      }
      if (state.sidebarMode === 'collection') saveSidebarState();
      state.sidebarMode = 'works';
      state.collectionUid = null;
      state.currentUid = null;
      state.currentWorkItem = null;
      state.activeCompositionIndex = null;
      state.poetView = 'genre';
      state.currentFilter = resolveValidFilter(poet, genreMeta.id);
      state.searchQuery = '';
      state.sidebarLimit = SIDEBAR_BATCH;
      state.pendingSidebarScroll = 0;
      syncSidebarSearchUI(poet);
      renderSidebarTabs(poet);
      renderSidebarList({ resetScroll: true });
      showGenreBrowse(poetId, genreMeta.id, params);
      return;
    }

    const genre = normalizeGenre(workMatch[1]);
    const id = parseInt(workMatch[2], 10);
    try {
      await ensureManifestForWork(poetId, genre, id, { token });
    } catch (err) {
      if (token !== state.routeToken) return;
      showRouteError(err && err.message);
      return;
    }
    if (token !== state.routeToken) return;
    cancelSidebarScrollSave(true);
    const item = findManifestItem(poetId, genre, id);
    if (!item) {
      showPoetLandingRoute(poetId, poet, new URLSearchParams());
      return;
    }

    const compSeg = segs[1];
    const compIndex = compSeg && /^\d+$/.test(compSeg) ? parseInt(compSeg, 10) : null;
    const coll = isCollectionItem(item);
    const prevMode = state.sidebarMode;
    const prevCollUid = state.collectionUid;
    const prevUid = state.currentUid;
    const prevFilter = state.currentFilter;
    const isReadAll = params.get('view') === 'all' || params.get('all') === '1';

    if (coll) {
      if (prevMode === 'collection' && prevCollUid !== item.uid) saveSidebarState();
      if (prevMode === 'works' && (state.poetView === 'landing' || state.poetView === 'genre')) {
        saveSidebarState();
      }
      if (prevMode !== 'collection' || prevCollUid !== item.uid) {
        state.sidebarMode = 'collection';
        state.collectionUid = item.uid;
        state.searchQuery = '';
        const savedC = getSavedCollectionState(poetId, item.uid) || {};
        state.sidebarLimit = Math.max(COLLECTION_BATCH, Number(savedC.limit) || COLLECTION_BATCH);
        state.pendingSidebarScroll = Number(savedC.scrollTop) || 0;
      }
      state.currentFilter = item.genre;
      state.activeCompositionIndex = compIndex;
    } else {
      if (prevMode === 'collection') saveSidebarState();
      const stayingInWorksGenre = prevMode === 'works' && Boolean(prevUid) &&
        prevFilter === item.genre && state.poetView === 'work';
      state.sidebarMode = 'works';
      state.collectionUid = null;
      state.currentFilter = item.genre;
      if (!stayingInWorksGenre) {
        state.searchQuery = '';
        state.sidebarLimit = SIDEBAR_BATCH;
        state.pendingSidebarScroll = 0;
      }
      state.activeCompositionIndex = null;
    }
    state.currentUid = item.uid;
    state.currentWorkItem = item;
    state.poetView = coll && !compIndex && !isReadAll ? 'collection' : 'work';
    state.jumpHighlightUid = null;
    syncSidebarSearchUI(poet);
    renderSidebarTabs(poet);
    renderSidebarList({ scrollActive: !coll || Boolean(compIndex) });

    if (compIndex) {
      try {
        const rec = await ensureWorkLoaded(poetId, item.uid);
        if (token !== state.routeToken) return;
        const slice = buildCompositionRecord(rec, compIndex);
        if (!slice) {
          showCollectionToc(poetId, item, params);
          return;
        }
        displayRecord(poetId, item, slice, { compositionIndex: compIndex, line: params.get('line') });
      } catch (err) {
        if (token !== state.routeToken) return;
        showRouteError(err && err.message);
      }
      return;
    }

    if (isReadAll) {
      try {
        const rec = await ensureWorkLoaded(poetId, item.uid);
        if (token !== state.routeToken) return;
        displayRecord(poetId, item, rec, { readAll: true, line: params.get('line') });
      } catch (err) {
        if (token !== state.routeToken) return;
        showRouteError(err && err.message);
      }
      return;
    }

    if (coll) {
      showCollectionToc(poetId, item, params);
      return;
    }

    try {
      const rec = await ensureWorkLoaded(poetId, item.uid);
      if (token !== state.routeToken) return;
      displayRecord(poetId, item, rec, { line: params.get('line') });
    } catch (err) {
      if (token !== state.routeToken) return;
      showRouteError(err && err.message);
    }
  }

  function handleRoute() {
    const token = ++state.routeToken;
    const route = parseHash();
    const segs = route.segs;
    const top = (segs[0] || '').toLowerCase();

    if (!top) {
      showHubView();
      return Promise.resolve();
    }
    if (top === 'search') {
      return showSearchPage(route.params, token);
    }
    if (top === 'bookmarks') {
      return showBookmarksPage(token);
    }
    if (top === 'recent') {
      showRecentPage();
      return Promise.resolve();
    }
    if (POET_META[top]) {
      return handlePoetRoute(top, segs.slice(1), route.params, token);
    }

    // Legacy fallback for old hash routes like #kafi-21, #dohre-5, #sakhi-1.
    const legacyMatch = route.raw.replace(/^#/, '').match(/^([a-zA-Z]+)-(\d+)$/);
    if (legacyMatch) {
      const g = legacyMatch[1].toLowerCase();
      const id = legacyMatch[2];
      let poetId = null;
      if (['kafi', 'dohre', 'baranmah', 'athwara', 'gandhan', 'siharfi', 'siharfian'].includes(g)) {
        poetId = 'bulleh-shah';
      } else if (['shabad', 'pada', 'padaavali', 'doha', 'dohe'].includes(g)) {
        poetId = 'sant-ravidas';
      } else if (g === 'salok') {
        poetId = 'sheikh-farid';
      } else if (['ramaini', 'sakhi', 'pad'].includes(g)) {
        poetId = 'sant-kabir';
      }
      if (poetId) {
        window.location.hash = `#/${poetId}/${g}-${id}`;
        return Promise.resolve();
      }
    }

    showHubView();
    return Promise.resolve();
  }

  function splitTranslationLines(text) {
    if (!text) return [];
    return String(text)
      .replace(/\r/g, '')
      .split(/\n+/)
      .map(s => s.trim())
      .filter(Boolean);
  }

  function stripNestedParens(text) {
    let out = String(text || '');
    let prev;
    do {
      prev = out;
      out = out.replace(/\([^()]*\)/g, ' ');
    } while (out !== prev);
    return out.replace(/\s+/g, ' ').trim();
  }

  function chooseLineMeaning(meaning, fallbackWord, lang) {
    let m = stripNestedParens(meaning);
    if (!m) return fallbackWord;

    const termMatch = m.match(/^(?:(?:a\s+)?(?:poetic|spiritual)\s+)?term\s*:\s*(.*)$/i);
    if (termMatch) {
      m = termMatch[1].trim();
      if (!m) return fallbackWord;
    }

    if (/^(?:(?:poetic|spiritual)\s+)?term$/i.test(m) || /^spiritual\s+(?:sense|term)$/i.test(m)) {
      return fallbackWord;
    }
    if (lang === 'en' && /[\u0900-\u097F]/.test(m)) return fallbackWord;
    if (lang === 'hi' && /^[A-Za-z\s.'-]+$/.test(m)) return fallbackWord;

    const first = m.split(/[,\/]/).map(s => s.trim()).find(Boolean);
    return first || m || fallbackWord;
  }

  function literalLineTranslation(glossText, lang) {
    if (!glossText) return '';
    let out = String(glossText).replace(/\r/g, '');
    const parenRe = /([^\s()]+)\s*\(((?:[^()]|\([^()]*\))*)\)/g;

    out = out.replace(parenRe, (_, word, meaning) => chooseLineMeaning(meaning, word, lang));
    out = out.replace(/[ \t]+/g, ' ').replace(/\s+([,.;:!?।॥])/g, '$1').trim();

    if (lang === 'en') {
      out = out.replace(/[\u0900-\u097F]+/g, '').replace(/\s{2,}/g, ' ').trim();
      if (out) out = out.charAt(0).toUpperCase() + out.slice(1);
    }
    return out;
  }

  function pairTranslationLines(translationLines) {
    const paired = [];
    for (let i = 0; i + 1 < translationLines.length; i += 2) {
      paired.push(`${translationLines[i]} ${translationLines[i + 1]}`.replace(/\s+/g, ' ').trim());
    }
    return paired;
  }

  function buildLineTranslations(data, lines, hiGlosses, enGlosses, hiTrans, enTrans) {
    let hiTransLines = splitTranslationLines(hiTrans);
    let enTransLines = splitTranslationLines(enTrans);
    const canPairLines = Array.isArray(data.lines) && data.lines.length === lines.length;
    const explicitHi = Array.isArray(data.hindi_line_translations) && data.hindi_line_translations.length === lines.length
      ? data.hindi_line_translations.map(s => String(s || '').trim())
      : null;
    const explicitEn = Array.isArray(data.english_line_translations) && data.english_line_translations.length === lines.length
      ? data.english_line_translations.map(s => String(s || '').trim())
      : null;
    let hiLines = explicitHi
      ? explicitHi.slice()
      : (hiTransLines.length === lines.length
        ? hiTransLines.slice()
        : (canPairLines && hiTransLines.length === lines.length * 2 ? pairTranslationLines(hiTransLines) : null));
    let enLines = explicitEn
      ? explicitEn.slice()
      : (enTransLines.length === lines.length
        ? enTransLines.slice()
        : (canPairLines && enTransLines.length === lines.length * 2 ? pairTranslationLines(enTransLines) : null));

    if ((!hiLines || !enLines) && Array.isArray(data.stanzas) && data.stanzas.length > 0) {
      const hiAll = [];
      const enAll = [];
      let hiOk = true;
      let enOk = true;

      data.stanzas.forEach(s => {
        const stanzaLines = s.lines || [];
        const count = stanzaLines.length;
        const ph = Array.isArray(s.poetic_hindi) ? s.poetic_hindi : (s.poetic_hindi ? String(s.poetic_hindi).split(/\n+/) : []);
        const pe = Array.isArray(s.poetic_english) ? s.poetic_english : (s.poetic_english ? String(s.poetic_english).split(/\n+/) : []);

        if (ph.length === count && count > 0) hiAll.push(...ph); else hiOk = false;
        if (pe.length === count && count > 0) enAll.push(...pe); else enOk = false;
      });

      if (hiOk && hiAll.length === lines.length) hiLines = hiAll;
      if (enOk && enAll.length === lines.length) enLines = enAll;
    }

    return lines.map((_, idx) => ({
      hi: (hiLines && hiLines[idx]) || literalLineTranslation(hiGlosses[idx] || '', 'hi'),
      en: (enLines && enLines[idx]) || literalLineTranslation(enGlosses[idx] || '', 'en')
    }));
  }

  // ===== Phase 3: Reader chrome, sections, anchors, progress & preferences =====
  function copyTextToClipboard(text, okMessage) {
    const nav = window.navigator || (typeof navigator !== 'undefined' ? navigator : null);
    if (nav && nav.clipboard && typeof nav.clipboard.writeText === 'function') {
      return nav.clipboard.writeText(String(text || '')).then(() => {
        showToast(okMessage || 'क्लिपबोर्ड पर कॉपी हो गया!');
        return true;
      }).catch(() => {
        showToast('कॉपी करने में त्रुटि हुई');
        return false;
      });
    }
    showToast('क्लिपबोर्ड उपलब्ध नहीं है');
    return Promise.resolve(false);
  }

  function updatePoemHeaderMeta(data) {
    const item = state.currentWorkItem || {};
    const scopeText = item.scope_label || SCOPE_LABELS[item.scope] || '';
    if (el.poemScopeBadge) {
      el.poemScopeBadge.hidden = !scopeText;
      el.poemScopeBadge.textContent = scopeText;
    }
    const composedAttr = data.attribution && typeof data.attribution === 'object'
      ? (data.attribution.author || data.attribution.author_label || '')
      : '';
    const attributionText = item.attribution_label ||
      (item.attribution_author ? `श्रेय: ${item.attribution_author}` : '') ||
      data.attribution_label ||
      (data.attribution_author ? `श्रेय: ${data.attribution_author}` : '') ||
      (composedAttr ? `श्रेय: ${composedAttr}` : '');
    if (el.poemAttributionBadge) {
      el.poemAttributionBadge.hidden = !attributionText;
      el.poemAttributionBadge.textContent = attributionText;
    }
    const notesCount = Array.isArray(data.notes) ? data.notes.length : 0;
    const variantsCount = Array.isArray(data.variants) ? data.variants.length : 0;
    if (el.poemNotesBadge) {
      el.poemNotesBadge.hidden = notesCount === 0;
      el.poemNotesBadge.textContent = notesCount ? `${notesCount} टिप्पणी` : '';
    }
    if (el.poemVariantsBadge) {
      el.poemVariantsBadge.hidden = variantsCount === 0;
      el.poemVariantsBadge.textContent = variantsCount ? `${variantsCount} पाठांतर` : '';
    }
  }

  function renderExtraItemHtml(item) {
    if (item === null || item === undefined) return '';
    if (typeof item === 'string') {
      return `<li class="reader-extra-item"><div class="reader-extra-text">${escapeHTML(item).replace(/\n/g, '<br>')}</div></li>`;
    }
    const text = item.text || item.content || '';
    const note = item.note || '';
    const kind = item.kind ? String(item.kind).replace(/_/g, ' ') : '';
    const parts = [];
    if (kind) parts.push(`<span class="reader-extra-kind">${escapeHTML(kind)}</span>`);
    if (note) parts.push(`<div class="reader-extra-note">${escapeHTML(note).replace(/\n/g, '<br>')}</div>`);
    if (text) parts.push(`<div class="reader-extra-text">${escapeHTML(text).replace(/\n/g, '<br>')}</div>`);
    if (item.source_ref) parts.push(`<span class="reader-extra-source">स्रोत: ${escapeHTML(String(item.source_ref))}</span>`);
    if (!parts.length) {
      try { parts.push(`<div class="reader-extra-text">${escapeHTML(JSON.stringify(item))}</div>`); } catch (_) { /* ignore */ }
    }
    return `<li class="reader-extra-item">${parts.join('')}</li>`;
  }

  function renderReaderExtras(data) {
    const notes = Array.isArray(data && data.notes) ? data.notes.filter(Boolean) : [];
    const variants = Array.isArray(data && data.variants) ? data.variants.filter(Boolean) : [];
    state.readerExtraFlags = { notes: notes.length > 0, variants: variants.length > 0 };

    if (el.sectionNotes) {
      el.sectionNotes.hidden = notes.length === 0;
      if (el.poemNotesContainer) {
        el.poemNotesContainer.innerHTML = notes.length
          ? `<details class="reader-extra-details" id="reader-notes-details">
              <summary><span>📝 टिप्पणियाँ</span><span class="reader-extra-count">${notes.length}</span></summary>
              <ol class="reader-extra-list">${notes.map(renderExtraItemHtml).join('')}</ol>
            </details>`
          : '';
      }
    }
    if (el.sectionVariants) {
      el.sectionVariants.hidden = variants.length === 0;
      if (el.poemVariantsContainer) {
        el.poemVariantsContainer.innerHTML = variants.length
          ? `<details class="reader-extra-details" id="reader-variants-details">
              <summary><span>🔀 पाठांतर</span><span class="reader-extra-count">${variants.length}</span></summary>
              <ol class="reader-extra-list">${variants.map(renderExtraItemHtml).join('')}</ol>
            </details>`
          : '';
      }
    }
  }

  function isReaderSectionVisible(sectionId) {
    const node = document.getElementById(sectionId);
    if (!node) return false;
    if (node.hidden) return false;
    if (node.style && node.style.display === 'none') return false;
    return true;
  }

  function getVisibleReaderSections() {
    const out = [];
    READER_SECTION_ORDER.forEach(id => {
      if (isReaderSectionVisible(id)) {
        const node = document.getElementById(id);
        if (node) out.push(node);
      }
    });
    return out;
  }

  function applySectionCollapsedState(sectionId, collapsed) {
    const meta = READER_SECTION_META[sectionId];
    if (!meta) return;
    const section = document.getElementById(sectionId);
    if (section && section.classList) section.classList.toggle('collapsed', Boolean(collapsed));
    const btn = meta.toggleId ? document.getElementById(meta.toggleId) : null;
    if (btn) {
      btn.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
      btn.textContent = collapsed ? '▸' : '▾';
      btn.title = collapsed ? 'अनुभाग खोलें' : 'अनुभाग संक्षिप्त करें';
    }
  }

  function applyCollapsedSections() {
    READER_SECTION_ORDER.forEach(sectionId => {
      if (!READER_SECTION_META[sectionId].toggleId) return;
      applySectionCollapsedState(sectionId, Boolean(state.collapsedSections && state.collapsedSections[sectionId]));
    });
  }

  function toggleSectionCollapse(sectionId, persist) {
    const meta = READER_SECTION_META[sectionId];
    if (!meta || !meta.toggleId) return;
    const section = document.getElementById(sectionId);
    if (!section) return;
    const next = !section.classList.contains('collapsed');
    if (!state.collapsedSections) state.collapsedSections = {};
    state.collapsedSections[sectionId] = next;
    applySectionCollapsedState(sectionId, next);
    if (persist !== false) persistCollapsedSections();
  }

  function applyCompactMode(enabled, persist) {
    state.compactMode = Boolean(enabled);
    if (el.poemView && el.poemView.classList) el.poemView.classList.toggle('compact-mode', state.compactMode);
    if (el.compactModeToggle) {
      el.compactModeToggle.setAttribute('aria-pressed', state.compactMode ? 'true' : 'false');
      el.compactModeToggle.classList.toggle('active', state.compactMode);
      el.compactModeToggle.title = state.compactMode ? 'सामान्य पठन पर लौटें' : 'संक्षिप्त पठन (शब्दार्थ छिपाएं)';
    }
    if (persist !== false) {
      try {
        localStorage.setItem(PREF_COMPACT_MODE_KEY, state.compactMode ? '1' : '0');
      } catch (_) { /* storage unavailable */ }
    }
  }

  function toggleCompactMode() {
    applyCompactMode(!state.compactMode, true);
    showToast(state.compactMode ? 'संक्षिप्त पठन चालू — शब्दार्थ छिपा है' : 'सामान्य पठन बहाल');
  }

  function setActiveReaderSection(sectionId) {
    if (!sectionId) return;
    state.activeReaderSection = sectionId;
    READER_SECTION_ORDER.forEach(id => {
      const meta = READER_SECTION_META[id];
      const nav = document.getElementById(meta.navId);
      if (!nav) return;
      const active = id === sectionId;
      if (nav.classList) nav.classList.toggle('active', active);
      if (active) nav.setAttribute('aria-current', 'true');
      else nav.removeAttribute('aria-current');
    });
    if (el.readerSectionSelect && el.readerSectionSelect.value !== sectionId) {
      el.readerSectionSelect.value = sectionId;
    }
  }

  function syncReaderSectionNav() {
    const visible = getVisibleReaderSections();
    const visibleIds = new Set(visible.map(node => node.id));
    READER_SECTION_ORDER.forEach(id => {
      const nav = document.getElementById(READER_SECTION_META[id].navId);
      if (nav) nav.hidden = !visibleIds.has(id);
    });
    if (el.readerSectionSelect) {
      el.readerSectionSelect.innerHTML = visible.map(node => {
        const meta = READER_SECTION_META[node.id];
        return `<option value="${escapeHTML(node.id)}">${escapeHTML(meta ? meta.label : node.id)}</option>`;
      }).join('');
    }
    let nextActive = state.activeReaderSection;
    if (!visibleIds.has(nextActive)) {
      nextActive = visible.length ? visible[0].id : '';
    }
    if (nextActive) setActiveReaderSection(nextActive);
  }

  function applyReaderExtrasVisibility() {
    const showExtras = state.viewMode === 'all' || state.viewMode === 'trans';
    if (el.sectionNotes) el.sectionNotes.hidden = !(state.readerExtraFlags.notes && showExtras);
    if (el.sectionVariants) el.sectionVariants.hidden = !(state.readerExtraFlags.variants && showExtras);
    syncReaderSectionNav();
  }

  function setReaderToolbarHidden(hidden) {
    const toolbar = el.readerToolbar;
    if (!toolbar || !toolbar.classList) return;
    if (hidden) {
      const active = document.activeElement;
      if (active && active !== document.body &&
          typeof toolbar.contains === 'function' && toolbar.contains(active)) {
        return;
      }
    }
    const next = Boolean(hidden);
    toolbar.classList.toggle('reader-toolbar-hidden', next);
    if (toolbar.setAttribute) toolbar.setAttribute('data-reader-toolbar', next ? 'hidden' : 'visible');
    state.readerToolbarHidden = next;
  }

  function setReaderMobileBarHidden(hidden) {
    const mobileBar = el.readerMobileBar;
    if (!mobileBar || !mobileBar.classList) return;
    if (hidden) {
      const active = document.activeElement;
      if (active && active !== document.body &&
          typeof mobileBar.contains === 'function' && mobileBar.contains(active)) {
        return;
      }
    }
    const next = Boolean(hidden);
    mobileBar.classList.toggle('reader-mobile-bar-hidden', next);
    if (mobileBar.setAttribute) mobileBar.setAttribute('data-reader-mobile-bar', next ? 'hidden' : 'visible');
    state.readerBottomBarHidden = next;
  }

  function resetReaderToolbar() {
    state.readerToolbarHidden = false;
    state.readerBottomBarHidden = false;
    state.readerScrollDirection = null;
    state.readerUpwardScrolls = 0;
    state.readerLastScrollAt = 0;
    state.lastReaderScrollY = Math.max(0, Number(window.scrollY || window.pageYOffset || 0) || 0);
    const toolbar = el.readerToolbar;
    if (toolbar && toolbar.classList) {
      toolbar.classList.remove('reader-toolbar-hidden');
      if (toolbar.removeAttribute) toolbar.removeAttribute('data-reader-toolbar');
    }
    const mobileBar = el.readerMobileBar;
    if (mobileBar && mobileBar.classList) {
      mobileBar.classList.remove('reader-mobile-bar-hidden');
      if (mobileBar.removeAttribute) mobileBar.removeAttribute('data-reader-mobile-bar');
    }
  }

  function updateReaderToolbarVisibility() {
    const toolbar = el.readerToolbar;
    const mobileBar = el.readerMobileBar;
    if (!toolbar && !mobileBar) return;
    const now = Date.now();
    const y = Math.max(0, Number(window.scrollY || window.pageYOffset || 0) || 0);
    const lastY = Number(state.lastReaderScrollY) || 0;
    const idle = now - (Number(state.readerLastScrollAt) || 0);
    state.readerLastScrollAt = now;
    if (y <= READER_TOOLBAR_TOP_ZONE) {
      state.lastReaderScrollY = y;
      state.readerScrollDirection = null;
      state.readerUpwardScrolls = 0;
      setReaderToolbarHidden(false);
      setReaderMobileBarHidden(false);
      return;
    }
    const delta = y - lastY;
    if (delta > READER_TOOLBAR_HIDE_DELTA) {
      state.lastReaderScrollY = y;
      state.readerScrollDirection = 'down';
      state.readerUpwardScrolls = 0;
      setReaderToolbarHidden(true);
      setReaderMobileBarHidden(true);
      return;
    }
    if (delta < -READER_TOOLBAR_REVEAL_DELTA) {
      state.lastReaderScrollY = y;
      const isNewUpGesture = state.readerScrollDirection !== 'up' || idle > READER_UP_SCROLL_GAP_MS;
      if (isNewUpGesture) {
        state.readerUpwardScrolls = (Number(state.readerUpwardScrolls) || 0) + 1;
      }
      state.readerScrollDirection = 'up';
      setReaderToolbarHidden(false);
      if (state.readerUpwardScrolls >= READER_BOTTOM_BAR_REVEAL_STEPS) {
        setReaderMobileBarHidden(false);
      }
    }
  }

  function updateReadingProgress() {
    const docEl = document.documentElement || {};
    const body = document.body || {};
    const scrollTop = Number(window.scrollY || window.pageYOffset || docEl.scrollTop || body.scrollTop || 0) || 0;
    const viewport = Number(window.innerHeight || docEl.clientHeight || 0) || 0;
    const fullHeight = Math.max(Number(docEl.scrollHeight || 0) || 0, Number(body.scrollHeight || 0) || 0);
    const scrollable = fullHeight - viewport;
    const pct = scrollable > 0 ? Math.max(0, Math.min(100, Math.round((scrollTop / scrollable) * 100))) : 0;
    if (el.readerProgressBar) el.readerProgressBar.style.width = `${pct}%`;
    if (el.readerProgress) el.readerProgress.setAttribute('aria-valuenow', String(pct));
  }

  function updateReaderScrollSpy() {
    if (!el.poemView || el.poemView.style.display === 'none') return;
    updateReadingProgress();
    const sections = getVisibleReaderSections();
    if (!sections.length) return;
    const rects = sections.map(section => {
      try {
        return typeof section.getBoundingClientRect === 'function' ? section.getBoundingClientRect() : null;
      } catch (_) {
        return null;
      }
    });
    const hasLayout = rects.some(r => r && (
      (Number(r.height) || 0) > 0 ||
      (Number(r.bottom) || 0) !== (Number(r.top) || 0)
    ));
    if (!hasLayout) return;
    let active = sections[0].id;
    sections.forEach((section, idx) => {
      const rect = rects[idx];
      if (!rect) return;
      const top = Number(rect.top) || 0;
      if (top <= 200) active = section.id;
    });
    if (active !== state.activeReaderSection) setActiveReaderSection(active);
  }

  function sectionIdForNavButton(node) {
    if (!node) return '';
    if (node.dataset && node.dataset.sectionTarget) return node.dataset.sectionTarget;
    for (let i = 0; i < READER_SECTION_ORDER.length; i++) {
      const id = READER_SECTION_ORDER[i];
      if (READER_SECTION_META[id].navId === node.id) return id;
    }
    return '';
  }

  function sectionIdForToggleButton(node) {
    if (!node) return '';
    if (node.dataset && node.dataset.sectionToggle) return node.dataset.sectionToggle;
    for (let i = 0; i < READER_SECTION_ORDER.length; i++) {
      const id = READER_SECTION_ORDER[i];
      if (READER_SECTION_META[id].toggleId === node.id) return id;
    }
    return '';
  }

  function jumpToReaderSection(sectionId) {
    const section = document.getElementById(sectionId);
    if (!section || !isReaderSectionVisible(sectionId)) return;
    if (section.classList && section.classList.contains('collapsed')) {
      toggleSectionCollapse(sectionId, true);
    }
    let top = 0;
    try {
      top = Number(section.getBoundingClientRect().top) || 0;
    } catch (_) { /* ignore */ }
    const target = Math.max(0, (Number(window.scrollY || 0) || 0) + top - 155);
    if (typeof window.scrollTo === 'function') {
      try { window.scrollTo({ top: target, behavior: smoothBehavior() }); } catch (_) { try { window.scrollTo(0, target); } catch (__) { /* ignore */ } }
    }
    setActiveReaderSection(sectionId);
  }

  function buildReaderLineHash(lineNo) {
    const item = state.currentWorkItem;
    if (!item) return window.location.hash || '';
    let base;
    if (state.activeCompositionIndex) {
      base = compositionHash(state.currentPoet, item, state.activeCompositionIndex);
    } else if (state.readAllMode) {
      base = workReadAllHash(state.currentPoet, item);
    } else {
      base = workHash(state.currentPoet, item);
    }
    const sep = base.includes('?') ? '&' : '?';
    return `${base}${sep}line=${lineNo}`;
  }

  function replaceHashSilently(hash) {
    try {
      const h = window.history || (typeof history !== 'undefined' ? history : null);
      if (h && typeof h.replaceState === 'function') h.replaceState(null, '', hash);
    } catch (_) { /* ignore */ }
  }

  function focusReaderLine(lineNo, options) {
    const n = parseInt(String(lineNo === undefined || lineNo === null ? '' : lineNo), 10);
    if (!Number.isFinite(n) || n < 1) return false;
    state.activeReaderLine = n;
    let target = document.getElementById(`line-${n}`);
    if (!target && typeof document.querySelector === 'function') {
      try {
        target = document.querySelector(`[data-reader-line="${n}"]`);
      } catch (_) { target = null; }
    }
    if (!target) return false;
    const originalSection = document.getElementById('section-original-text');
    if (originalSection && originalSection.classList && originalSection.classList.contains('collapsed')) {
      applySectionCollapsedState('section-original-text', false);
      if (state.collapsedSections) delete state.collapsedSections['section-original-text'];
      persistCollapsedSections();
    }
    if (originalSection && (originalSection.style.display === 'none' || originalSection.hidden)) {
      applyViewMode('all', false);
    }
    if (state.readerHighlightedLineEl && state.readerHighlightedLineEl !== target &&
        state.readerHighlightedLineEl.classList) {
      state.readerHighlightedLineEl.classList.remove('line-highlight');
    }
    state.readerHighlightedLineEl = target;
    if (target.classList) target.classList.add('line-highlight');
    const scrollTarget = () => {
      if (!target.scrollIntoView) return;
      try {
        target.scrollIntoView({ block: 'center', behavior: options && options.instant ? 'auto' : smoothBehavior() });
      } catch (_) {
        try { target.scrollIntoView(); } catch (__) { /* ignore */ }
      }
    };
    scrollTarget();
    if (options && options.fromRoute) setTimeout(scrollTarget, 40);
    if (options && options.updateUrl) replaceHashSilently(buildReaderLineHash(n));
    return true;
  }

  function currentReaderRouteKey() {
    if (!state.currentWorkItem || !state.currentPoet) return '';
    return `${state.currentPoet}:${state.currentWorkItem.uid}:${state.activeCompositionIndex || 0}:${state.readAllMode ? 'all' : 'one'}`;
  }

  function scheduleReaderScrollSave() {
    const key = currentReaderRouteKey();
    if (!key) return;
    clearTimeout(state.readerScrollTimer);
    state.readerScrollTimer = setTimeout(() => {
      state.readerScrollTimer = null;
      if (!state.currentWorkItem) return;
      const keyNow = currentReaderRouteKey();
      if (!keyNow) return;
      const top = Math.max(0, Math.round(Number(window.scrollY || 0) || 0));
      state.readerScrollMap[keyNow] = top;
      const keys = Object.keys(state.readerScrollMap);
      if (keys.length > MAX_READER_SCROLL_ENTRIES) {
        keys.slice(0, keys.length - MAX_READER_SCROLL_ENTRIES).forEach(k => { delete state.readerScrollMap[k]; });
      }
      persistReaderScrollMap();
    }, 180);
  }

  function restoreReaderScrollForCurrent() {
    const key = currentReaderRouteKey();
    const saved = key ? Number(state.readerScrollMap[key]) || 0 : 0;
    const top = saved > 0 ? saved : 0;
    if (typeof window.scrollTo === 'function') {
      try { window.scrollTo({ top, behavior: 'auto' }); } catch (_) { try { window.scrollTo(0, top); } catch (__) { /* ignore */ } }
    }
  }

  function resetReaderChrome() {
    if (state.readerHighlightedLineEl && state.readerHighlightedLineEl.classList) {
      state.readerHighlightedLineEl.classList.remove('line-highlight');
    }
    state.readerHighlightedLineEl = null;
    state.activeReaderLine = null;
    state.activeReaderSection = 'section-original-text';
    if (document.body && document.body.classList) document.body.classList.remove('reader-active');
    if (state.readerScrollTimer) {
      clearTimeout(state.readerScrollTimer);
      state.readerScrollTimer = null;
    }
    if (el.readerProgressBar) el.readerProgressBar.style.width = '0%';
    if (el.readerProgress) el.readerProgress.setAttribute('aria-valuenow', '0');
    resetReaderToolbar();
  }

  function buildCurrentDeepLink() {
    const href = String(window.location.href || '');
    if (state.activeReaderLine) {
      const base = href.split('#')[0];
      return `${base}${buildReaderLineHash(state.activeReaderLine)}`;
    }
    return href;
  }

  function copyReaderDeepLink() {
    return copyTextToClipboard(buildCurrentDeepLink(), 'रचना का स्थायी लिंक कॉपी हो गया!');
  }

  function updateTocBookmarkButton() {
    if (state.poetView !== 'collection' || !state.currentUid) return;
    const btn = document.getElementById('toc-bookmark-btn');
    if (!btn) return;
    const active = state.bookmarks.has(state.currentUid);
    btn.textContent = active ? '★ संग्रह सहेजा गया' : '☆ संग्रह सहेजें';
    if (btn.classList) btn.classList.toggle('active', active);
    btn.setAttribute('aria-pressed', active ? 'true' : 'false');
  }

  function renderPoemReader(data) {
    el.poemGenreBadge.textContent = data.genre_label || data.genre;
    el.poemIndexBadge.textContent = `# ${data.id}`;

    if (data.raga) {
      el.poemRagaBadge.style.display = 'inline-flex';
      el.poemRagaBadge.textContent = data.raga;
    } else {
      el.poemRagaBadge.style.display = 'none';
    }

    el.poemTitleDev.textContent = data.title;
    el.poemTitleEn.textContent = data.theme || data.title_english || '';

    // Verses & Glosses normalization across both Bulleh Shah and Ravidas schemas
    let lines = [];
    let hiGlosses = [];
    let enGlosses = [];

    if (Array.isArray(data.lines) && data.lines.length > 0) {
      lines = data.lines;
      hiGlosses = data.hindi_gloss || [];
      enGlosses = data.english_gloss || [];
    } else if (Array.isArray(data.stanzas) && data.stanzas.length > 0) {
      data.stanzas.forEach(s => {
        (s.lines || []).forEach(l => {
          lines.push(l.original || '');
          hiGlosses.push(l.hindi_gloss || '');
          enGlosses.push(l.english_gloss || '');
        });
      });
    } else if (Array.isArray(data.original_verses)) {
      lines = data.original_verses;
    }

    // Translations
    let hiTrans = data.hindi_translation || data.translation_hindi || data.verse_hi || '';
    if (!hiTrans && Array.isArray(data.stanzas)) {
      hiTrans = data.stanzas.map(s => Array.isArray(s.poetic_hindi) ? s.poetic_hindi.join('\n') : (s.poetic_hindi || '')).filter(Boolean).join('\n\n');
    }

    let enTrans = data.english_translation || data.translation_english || data.verse_en || '';
    if (!enTrans && Array.isArray(data.stanzas)) {
      enTrans = data.stanzas.map(s => Array.isArray(s.poetic_english) ? s.poetic_english.join('\n') : (s.poetic_english || '')).filter(Boolean).join('\n\n');
    }

    const lineTranslations = buildLineTranslations(data, lines, hiGlosses, enGlosses, hiTrans, enTrans);
    const lineWordMaps = lines.map((_, idx) => buildLineWordMap(hiGlosses[idx] || '', enGlosses[idx] || ''));

    state.currentPoemContext = {
      poetId: state.currentPoet,
      uid: data.uid,
      lines,
      hiGlosses,
      enGlosses,
      lineTranslations,
      lineWordMaps
    };
    hideWordPopover();

    // 1. Complete original text (clean, uninterrupted reading with clickable words)
    if (el.poemOriginalContainer) {
      el.poemOriginalContainer.innerHTML = lines.map((line, idx) => {
        const rendered = renderClickableLine(line || '', idx);
        const n = idx + 1;
        return rendered.trim()
          ? `<div class="original-text-line" id="line-${n}" data-line-number="${n}"><button type="button" class="line-anchor-btn" data-line-number="${n}" aria-label="पंक्ति ${n} का स्थायी लिंक" title="पंक्ति ${n} का लिंक">#${n}</button>${rendered}</div>`
          : '';
      }).join('');
    }

    // 2. Original verses with word-by-word Hindi & English gloss and line translations
    // When a record provides sloka_cards (e.g., Sant Saami thematic chapters), render each
    // complete sloka with full Hindi & English meanings, bilingual explanation, and word glosses.
    if (Array.isArray(data.sloka_cards) && data.sloka_cards.length > 0) {
      el.poemVersesContainer.innerHTML = data.sloka_cards.map(card => {
        const idxs = Array.isArray(card.line_indices) ? card.line_indices : [];
        const fullSlokaHtml = idxs.map(idx => {
          const rendered = renderClickableLine(lines[idx] || '', idx);
          return rendered.trim() ? `<div class="sloka-full-line">${rendered}</div>` : '';
        }).join('');
        const fullHi = String(card.full_hi || '').replace(/\n/g, '<br>');
        const fullEn = String(card.full_en || '').replace(/\n/g, '<br>');
        const expHi = String(card.explanation_hi || '').trim();
        const expEn = String(card.explanation_en || '').trim();
        const wordCardsHtml = idxs.map(idx => {
          const hi = hiGlosses[idx] || '';
          const en = enGlosses[idx] || '';
          const hiLineTrans = (lineTranslations[idx] && lineTranslations[idx].hi) || '';
          const enLineTrans = (lineTranslations[idx] && lineTranslations[idx].en) || '';
          return `
            <div class="verse-group-card sloka-line-gloss-card" data-reader-line="${idx + 1}">
              <div class="verse-devanagari">${renderClickableLine(lines[idx] || '', idx)}</div>
              ${hi ? `
                <div class="gloss-block hindi-gloss">
                  <span class="gloss-lang-badge">🇮🇳 हिन्दी पदच्छेद</span>
                  <div class="gloss-text">${escapeHTML(hi)}</div>
                </div>
              ` : ''}
              ${en ? `
                <div class="gloss-block english-gloss">
                  <span class="gloss-lang-badge">🇬🇧 English Gloss</span>
                  <div class="gloss-text">${escapeHTML(en)}</div>
                </div>
              ` : ''}
              ${(hiLineTrans || enLineTrans) ? `
                <div class="line-translation-block">
                  ${hiLineTrans ? `
                    <div class="line-translation-row hindi-line-translation">
                      <span class="line-translation-label">🇮🇳 हिन्दी पंक्ति अनुवाद</span>
                      <div class="line-translation-text" lang="hi">${escapeHTML(hiLineTrans)}</div>
                    </div>
                  ` : ''}
                  ${enLineTrans ? `
                    <div class="line-translation-row english-line-translation">
                      <span class="line-translation-label">🇬🇧 English Line Translation</span>
                      <div class="line-translation-text" lang="en">${escapeHTML(enLineTrans)}</div>
                    </div>
                  ` : ''}
                </div>
              ` : ''}
            </div>
          `;
        }).join('');

        return `
          <article class="sloka-study-card" id="sloka-${card.sloka_num}">
            <div class="sloka-study-header">
              <span class="sloka-num-badge">श्लोक ${card.sloka_num}</span>
              ${card.source_ref ? `<span class="sloka-source-ref">${escapeHTML(card.source_ref)}</span>` : ''}
            </div>

            <div class="sloka-full-block">
              <div class="sloka-block-label">📜 सम्पूर्ण श्लोक (Full Sloka)</div>
              <div class="sloka-full-text">${fullSlokaHtml}</div>
            </div>

            <div class="sloka-full-meaning-grid">
              <div class="sloka-meaning-card sloka-meaning-hi">
                <div class="sloka-block-label">🇮🇳 सम्पूर्ण हिन्दी भावार्थ (Full Hindi Meaning)</div>
                <div class="sloka-meaning-body" lang="hi">${fullHi}</div>
              </div>
              <div class="sloka-meaning-card sloka-meaning-en">
                <div class="sloka-block-label">🇬🇧 Full English Meaning</div>
                <div class="sloka-meaning-body" lang="en">${fullEn}</div>
              </div>
            </div>

            ${(expHi || expEn) ? `
              <div class="sloka-explanation-box">
                <div class="sloka-block-label">💡 व्याख्या एवं तात्पर्य (Explanation)</div>
                ${expHi ? `<p class="sloka-exp-hi" lang="hi">${escapeHTML(expHi)}</p>` : ''}
                ${expEn ? `<p class="sloka-exp-en" lang="en">${escapeHTML(expEn)}</p>` : ''}
              </div>
            ` : ''}

            <details class="sloka-word-details" open>
              <summary>🔍 पंक्ति-वार शब्दार्थ एवं पदच्छेद (Word-by-Word Gloss)</summary>
              <div class="sloka-word-list">${wordCardsHtml}</div>
            </details>
          </article>
        `;
      }).join('');
    } else {
      el.poemVersesContainer.innerHTML = lines.map((line, idx) => {
        const hi = hiGlosses[idx] || '';
        const en = enGlosses[idx] || '';
        const hiLineTrans = (lineTranslations[idx] && lineTranslations[idx].hi) || '';
        const enLineTrans = (lineTranslations[idx] && lineTranslations[idx].en) || '';

        return `
          <div class="verse-group-card" data-reader-line="${idx + 1}">
            <div class="verse-devanagari">${renderClickableLine(line || '', idx)}</div>
            ${hi ? `
              <div class="gloss-block hindi-gloss">
                <span class="gloss-lang-badge">🇮🇳 हिन्दी पदच्छेद</span>
                <div class="gloss-text">${escapeHTML(hi)}</div>
              </div>
            ` : ''}
            ${en ? `
              <div class="gloss-block english-gloss">
                <span class="gloss-lang-badge">🇬🇧 English Gloss</span>
                <div class="gloss-text">${escapeHTML(en)}</div>
              </div>
            ` : ''}
            ${(hiLineTrans || enLineTrans) ? `
              <div class="line-translation-block">
                ${hiLineTrans ? `
                  <div class="line-translation-row hindi-line-translation">
                    <span class="line-translation-label">🇮🇳 हिन्दी पंक्ति अनुवाद</span>
                    <div class="line-translation-text" lang="hi">${escapeHTML(hiLineTrans)}</div>
                  </div>
                ` : ''}
                ${enLineTrans ? `
                  <div class="line-translation-row english-line-translation">
                    <span class="line-translation-label">🇬🇧 English Line Translation</span>
                    <div class="line-translation-text" lang="en">${escapeHTML(enLineTrans)}</div>
                  </div>
                ` : ''}
              </div>
            ` : ''}
          </div>
        `;
      }).join('');
    }

    el.poemTransHindi.innerHTML = (hiTrans || 'काव्यानुवाद उपलब्ध नहीं है।').replace(/\n/g, '<br>');
    el.poemTransEnglish.innerHTML = (enTrans || 'English verse translation unavailable.').replace(/\n/g, '<br>');


    // Commentary
    el.poemCommentary.innerHTML = formatCommentaryMarkdown(data.commentary || 'दार्शनिक भावार्थ उपलब्ध नहीं है।');

    // Header meta (scope, attribution, notes/variants) + collapsible extras
    updatePoemHeaderMeta(data);
    renderReaderExtras(data);

    // Update Bookmark Button
    const isBookmarked = state.bookmarks.has(data.uid);
    if (el.bookmarkToggleBtn) {
      el.bookmarkToggleBtn.textContent = isBookmarked ? '★' : '☆';
      el.bookmarkToggleBtn.style.color = isBookmarked ? 'var(--gold-primary)' : 'inherit';
      el.bookmarkToggleBtn.title = isBookmarked ? 'पसंदीदा से हटाएं' : 'पसंदीदा में जोड़ें';
    }

    // Reader chrome: compact mode, collapsed sections, view mode, nav & progress
    applyCompactMode(state.compactMode, false);
    applyCollapsedSections();
    updateNavigationControls(data.uid);
    applyViewMode(state.viewMode || 'all');
    setTimeout(() => {
      updateReaderScrollSpy();
      updateReadingProgress();
    }, 0);
  }

  function syncViewModeTabs() {
    if (!el.viewModeTabs || !el.viewModeTabs.length) return;
    el.viewModeTabs.forEach(tab => {
      const active = tab.dataset.mode === state.viewMode;
      tab.classList.toggle('active', active);
      tab.setAttribute('role', 'tab');
      tab.setAttribute('aria-selected', active ? 'true' : 'false');
      tab.setAttribute('tabindex', active ? '0' : '-1');
    });
  }

  function setFontScale(nextScale, persist) {
    const clamped = Math.round(Math.max(0.8, Math.min(1.35, Number(nextScale) || 1)) * 100) / 100;
    state.fontScale = clamped;
    document.documentElement.style.setProperty('--reader-font-scale', clamped);
    if (persist !== false) {
      try {
        localStorage.setItem(PREF_FONT_SCALE_KEY, String(clamped));
      } catch (_) { /* storage unavailable */ }
    }
  }

  function applyViewMode(mode, persist) {
    const normalized = VALID_VIEW_MODES.includes(mode) ? mode : 'all';
    state.viewMode = normalized;
    hideWordPopover();
    if (persist !== false) {
      try {
        localStorage.setItem(PREF_VIEW_MODE_KEY, normalized);
      } catch (_) { /* storage unavailable */ }
    }

    const sections = {
      original: document.getElementById('section-original-text'),
      gloss: document.getElementById('section-gloss-text'),
      trans: document.getElementById('section-translations'),
      commentary: document.getElementById('section-commentary')
    };

    const visibility = {
      all: { original: true, gloss: true, trans: true, commentary: true },
      verses: { original: true, gloss: false, trans: false, commentary: false },
      gloss: { original: false, gloss: true, trans: false, commentary: false },
      trans: { original: false, gloss: false, trans: true, commentary: true }
    }[normalized] || { original: true, gloss: true, trans: true, commentary: true };

    Object.keys(sections).forEach(key => {
      if (sections[key]) {
        sections[key].style.display = visibility[key] ? 'block' : 'none';
      }
    });
    applyReaderExtrasVisibility();
    syncViewModeTabs();
  }

  function setElementEventAction(node, eventName, propName, handler) {
    if (!node) return;
    const wrapped = function (e) {
      if (e && e.__mysticHandled) return;
      if (e && typeof e === 'object') {
        try { e.__mysticHandled = true; } catch (_) { /* ignore */ }
      }
      if (typeof handler === 'function') return handler(e);
    };
    node[propName] = handler ? wrapped : null;
    if (!node._mysticBoundEvents) node._mysticBoundEvents = {};
    if (!node._mysticBoundEvents[eventName]) {
      node._mysticBoundEvents[eventName] = true;
      node.addEventListener(eventName, (e) => {
        const fn = node[propName];
        if (typeof fn === 'function') fn(e);
      });
    }
  }

  function setNavigationButton(btn, disabled, handler, title) {
    if (!btn) return;
    btn.disabled = Boolean(disabled);
    setElementEventAction(btn, 'click', 'onclick', handler || null);
    if (title !== undefined) btn.title = title;
    if (btn.setAttribute) btn.setAttribute('aria-disabled', disabled ? 'true' : 'false');
  }

  function updateNavigationControls(currentUid) {
    const item = state.currentWorkItem;
    const poetId = state.currentPoet;
    const toc = item && Array.isArray(item.composition_toc) ? item.composition_toc : [];
    const hasCollectionToc = toc.length > 1;
    const list = getFilteredManifest();
    let workList = list.slice();
    if (item && !workList.some(i => i.uid === item.uid)) {
      const poet = state.poets[poetId];
      const manifest = poet && Array.isArray(poet.manifest) ? poet.manifest : [];
      const sameGenre = item.genre
        ? manifest.filter(i => normalizeGenre(i.genre) === normalizeGenre(item.genre))
        : [];
      workList = sameGenre.length ? sameGenre : manifest.slice();
    }
    const workIdx = item ? workList.findIndex(i => i.uid === (currentUid || item.uid)) : -1;
    const prevWork = workIdx > 0 ? workList[workIdx - 1] : null;
    const nextWork = workIdx >= 0 && workIdx < workList.length - 1 ? workList[workIdx + 1] : null;

    const isComposition = hasCollectionToc && Boolean(state.activeCompositionIndex);
    let prevPrimary = null;
    let nextPrimary = null;
    let prevPrimaryHash = '';
    let nextPrimaryHash = '';
    let prevTitle = 'पिछली रचना उपलब्ध नहीं';
    let nextTitle = 'अगली रचना उपलब्ध नहीं';

    if (isComposition) {
      const compIdx = toc.findIndex(t => Number(t.index) === Number(state.activeCompositionIndex));
      const prevComp = compIdx > 0 ? toc[compIdx - 1] : null;
      const nextComp = compIdx >= 0 && compIdx < toc.length - 1 ? toc[compIdx + 1] : null;
      if (prevComp) {
        prevPrimary = prevComp;
        prevPrimaryHash = compositionHash(poetId, item, prevComp.index);
        prevTitle = `पिछली रचना: ${prevComp.title || prevComp.index}`;
      }
      if (nextComp) {
        nextPrimary = nextComp;
        nextPrimaryHash = compositionHash(poetId, item, nextComp.index);
        nextTitle = `अगली रचना: ${nextComp.title || nextComp.index}`;
      }
    } else {
      if (prevWork) {
        prevPrimary = prevWork;
        prevPrimaryHash = workHash(poetId, prevWork);
        prevTitle = `पिछला कार्य: ${prevWork.title || prevWork.uid}`;
      }
      if (nextWork) {
        nextPrimary = nextWork;
        nextPrimaryHash = workHash(poetId, nextWork);
        nextTitle = `अगला कार्य: ${nextWork.title || nextWork.uid}`;
      }
    }

    const goPrev = () => { if (prevPrimary && prevPrimaryHash) window.location.hash = prevPrimaryHash; };
    const goNext = () => { if (nextPrimary && nextPrimaryHash) window.location.hash = nextPrimaryHash; };

    setNavigationButton(el.prevPoemBtn, !prevPrimary, goPrev, prevTitle);
    setNavigationButton(el.nextPoemBtn, !nextPrimary, goNext, nextTitle);

    setNavigationButton(
      el.backToTocBtn,
      !hasCollectionToc,
      hasCollectionToc ? () => { window.location.hash = workHash(poetId, item); } : null,
      hasCollectionToc ? `संग्रह सूची: ${item.title || ''}` : 'संग्रह सूची उपलब्ध नहीं'
    );
    if (el.backToTocBtn) el.backToTocBtn.hidden = !hasCollectionToc;

    const showWorkNav = hasCollectionToc && isComposition;
    if (el.readerWorkNav) el.readerWorkNav.hidden = !showWorkNav;
    setNavigationButton(
      el.prevWorkBtn,
      !prevWork,
      prevWork ? () => { window.location.hash = workHash(poetId, prevWork); } : null,
      prevWork ? `पिछला कार्य: ${prevWork.title || prevWork.uid}` : 'पिछला कार्य उपलब्ध नहीं'
    );
    setNavigationButton(
      el.nextWorkBtn,
      !nextWork,
      nextWork ? () => { window.location.hash = workHash(poetId, nextWork); } : null,
      nextWork ? `अगला कार्य: ${nextWork.title || nextWork.uid}` : 'अगला कार्य उपलब्ध नहीं'
    );

    setNavigationButton(el.mobilePrevBtn, !prevPrimary, goPrev, prevTitle);
    setNavigationButton(el.mobileNextBtn, !nextPrimary, goNext, nextTitle);
    if (el.mobileTocBtn) {
      setElementEventAction(el.mobileTocBtn, 'click', 'onclick', () => {
        if (hasCollectionToc && item) window.location.hash = workHash(poetId, item);
        else openMobileSidebar();
      });
      el.mobileTocBtn.title = hasCollectionToc ? 'संग्रह सूची खोलें' : 'रचना सूची खोलें';
    }

    if (el.returnHubBtn) {
      setElementEventAction(el.returnHubBtn, 'click', 'onclick', () => {
        window.location.hash = '#/';
      });
    }
  }


  // Utilities
  const WORD_TOKEN_RE = /^([।॥,.;:!?"'“”‘’()[\]{}–—\-]*)(.*?)([।॥,.;:!?"'“”‘’()[\]{}–—\-]*)$/;
  const WORD_HAS_LETTER_RE = /[A-Za-z\u0900-\u097F]/;
  const WORD_PUNCT_TRIM_RE = /^[।॥,.;:!?"'“”‘’()[\]{}–—\-]+|[।॥,.;:!?"'“”‘’()[\]{}–—\-]+$/g;

  function cleanWordToken(word) {
    return String(word || '').replace(WORD_PUNCT_TRIM_RE, '').trim();
  }

  function exactWordKey(word) {
    return cleanWordToken(word).toLowerCase();
  }

  function foldSearchText(str) {
    return String(str || '')
      .toLowerCase()
      .replace(/ॻ/g, 'ग')
      .replace(/ॼ/g, 'ज')
      .replace(/ॾ/g, 'ड')
      .replace(/ॿ/g, 'ब')
      .replace(/ँ/g, 'ं')
      .replace(/़/g, '');
  }

  function looseWordKey(word) {
    return foldSearchText(exactWordKey(word));
  }

  function parseGlossPairs(glossText) {
    if (!glossText) return [];
    const pairs = [];
    const re = /([^\s()]+)\s*\(((?:[^()]|\([^()]*\))*)\)/g;
    let m;
    while ((m = re.exec(String(glossText))) !== null) {
      const clean = cleanWordToken(m[1]);
      const meaning = String(m[2] || '').replace(/\s+/g, ' ').trim();
      if (!clean || !WORD_HAS_LETTER_RE.test(clean) || !meaning) continue;
      pairs.push({ raw: m[1], clean, key: exactWordKey(clean), loose: looseWordKey(clean), meaning });
    }
    return pairs;
  }

  function buildLineWordMap(hiGloss, enGloss) {
    const hiPairs = parseGlossPairs(hiGloss);
    const enPairs = parseGlossPairs(enGloss);
    const hiMap = new Map();
    const hiLooseMap = new Map();
    const alignedMap = new Map();
    const alignedLooseMap = new Map();

    hiPairs.forEach(p => {
      if (!hiMap.has(p.key)) hiMap.set(p.key, p);
      if (!hiLooseMap.has(p.loose)) hiLooseMap.set(p.loose, p);
    });

    if (hiPairs.length > 0 && hiPairs.length === enPairs.length) {
      hiPairs.forEach((hp, idx) => {
        const ep = enPairs[idx];
        const entry = { dev: hp.clean, roman: ep.clean, hi: hp.meaning, en: ep.meaning };
        if (!alignedMap.has(hp.key)) alignedMap.set(hp.key, entry);
        if (!alignedLooseMap.has(hp.loose)) alignedLooseMap.set(hp.loose, entry);
      });
    }

    return { hiMap, hiLooseMap, alignedMap, alignedLooseMap };
  }

  function renderClickableLine(line, lineIdx) {
    if (!line) return '';
    return String(line).split(/(\s+)/).map(part => {
      if (!part || /^\s+$/.test(part)) return part;
      const m = part.match(WORD_TOKEN_RE);
      const lead = m ? m[1] : '';
      const core = m ? m[2] : part;
      const trail = m ? m[3] : '';
      if (!core || !WORD_HAS_LETTER_RE.test(core)) {
        return escapeHTML(part);
      }
      return `${escapeHTML(lead)}<span class="g-word" role="button" tabindex="0" data-line-idx="${lineIdx}" data-word="${escapeHTML(core)}">${escapeHTML(core)}</span>${escapeHTML(trail)}`;
    }).join('');
  }

  function extractPoetLines(poetId, rec) {
    if (poetId === 'bulleh-shah' && Array.isArray(rec.stanzas)) {
      const rows = [];
      rec.stanzas.forEach(s => {
        (s.lines || []).forEach(l => {
          rows.push([l.original || '', l.hindi_gloss || '', l.english_gloss || '']);
        });
      });
      return rows;
    }
    const ls = Array.isArray(rec.lines) ? rec.lines : [];
    const hi = Array.isArray(rec.hindi_gloss) ? rec.hindi_gloss : [];
    const en = Array.isArray(rec.english_gloss) ? rec.english_gloss : [];
    return ls.map((orig, i) => [orig || '', hi[i] || '', en[i] || '']);
  }

  function ensurePoetWordIndex(poetId) {
    if (state.poetWordIndex[poetId]) return state.poetWordIndex[poetId];
    const poet = state.poets[poetId];
    const counts = new Map();
    const looseCounts = new Map();
    const glossVotes = new Map();
    const looseGlossVotes = new Map();

    if (poet && Array.isArray(poet.manifest)) {
      poet.manifest.forEach(item => {
        const rec = poet.data && poet.data[item.uid];
        if (!rec) return;
        const rows = extractPoetLines(poetId, rec);
        rows.forEach(([orig, hiG, enG]) => {
          String(orig || '').split(/\s+/).forEach(tok => {
            const k = exactWordKey(tok);
            if (!k || !WORD_HAS_LETTER_RE.test(k)) return;
            counts.set(k, (counts.get(k) || 0) + 1);
            const lk = looseWordKey(tok);
            looseCounts.set(lk, (looseCounts.get(lk) || 0) + 1);
          });

          const hp = parseGlossPairs(hiG);
          const ep = parseGlossPairs(enG);
          if (hp.length > 0 && hp.length === ep.length) {
            hp.forEach((h, i) => {
              const e = ep[i];
              const sig = `${h.meaning}\u0000${e.meaning}\u0000${e.clean}`;
              let b = glossVotes.get(h.key);
              if (!b) { b = new Map(); glossVotes.set(h.key, b); }
              b.set(sig, (b.get(sig) || 0) + 1);

              let lb = looseGlossVotes.get(h.loose);
              if (!lb) { lb = new Map(); looseGlossVotes.set(h.loose, lb); }
              lb.set(sig, (lb.get(sig) || 0) + 1);
            });
          }
        });
      });
    }

    function pickBest(votesMap) {
      const out = new Map();
      votesMap.forEach((bucket, key) => {
        let bestSig = '';
        let bestN = 0;
        bucket.forEach((n, sig) => {
          if (n > bestN) { bestN = n; bestSig = sig; }
        });
        if (bestSig) {
          const [hi, en, roman] = bestSig.split('\u0000');
          out.set(key, { hi, en, roman });
        }
      });
      return out;
    }

    const index = {
      counts,
      looseCounts,
      alignedGloss: pickBest(glossVotes),
      looseAlignedGloss: pickBest(looseGlossVotes)
    };
    state.poetWordIndex[poetId] = index;
    return index;
  }

  function positionWordPopover(anchorEl) {
    const pop = el.wordPopover;
    if (!pop || !anchorEl) return;
    const r = anchorEl.getBoundingClientRect();
    const pw = Math.min(340, window.innerWidth - 24);
    const left = Math.max(12, Math.min(r.left, window.innerWidth - pw - 12));
    const below = r.bottom + 8;
    const ph = pop.offsetHeight || 160;
    const top = below + ph > window.innerHeight - 12 ? Math.max(12, r.top - ph - 8) : below;
    pop.style.left = `${left}px`;
    pop.style.top = `${top}px`;
  }

  function isWordPopoverOpen() {
    return Boolean(el.wordPopover && !el.wordPopover.hidden);
  }

  function isShortcutsDialogOpen() {
    return Boolean(el.shortcutsDialog && !el.shortcutsDialog.hidden);
  }

  function openShortcutsDialog() {
    if (!el.shortcutsDialog) return;
    shortcutsReturnFocus = document.activeElement || el.shortcutsHelpBtn || null;
    el.shortcutsDialog.hidden = false;
    if (el.shortcutsHelpBtn) el.shortcutsHelpBtn.setAttribute('aria-expanded', 'true');
    focusElement(el.shortcutsCloseBtn || getFocusable(el.shortcutsDialog)[0]);
  }

  function closeShortcutsDialog() {
    if (!el.shortcutsDialog || el.shortcutsDialog.hidden) return;
    el.shortcutsDialog.hidden = true;
    if (el.shortcutsHelpBtn) el.shortcutsHelpBtn.setAttribute('aria-expanded', 'false');
    focusElement(shortcutsReturnFocus || el.shortcutsHelpBtn);
    shortcutsReturnFocus = null;
  }

  function hideWordPopover(options) {
    const wasOpen = isWordPopoverOpen();
    const focusInside = Boolean(wasOpen && el.wordPopover && document.activeElement && (
      document.activeElement === el.wordPopover ||
      (typeof el.wordPopover.contains === 'function' && el.wordPopover.contains(document.activeElement))
    ));
    const restoreTarget = state.activeWordEl || wordPopoverReturnFocus;
    if (el.wordPopover) el.wordPopover.hidden = true;
    if (state.activeWordEl) {
      state.activeWordEl.classList.remove('active-word');
      state.activeWordEl = null;
    }
    wordPopoverReturnFocus = null;
    if (wasOpen && focusInside && (!options || options.restoreFocus !== false)) {
      focusElement(restoreTarget);
    }
  }

  function showWordPopover(anchorEl) {
    const ctx = state.currentPoemContext;
    if (!ctx || !el.wordPopover || !anchorEl) return;

    if (state.activeWordEl === anchorEl && !el.wordPopover.hidden) {
      hideWordPopover();
      return;
    }
    const wasOpen = isWordPopoverOpen();
    if (!wasOpen) wordPopoverReturnFocus = document.activeElement || anchorEl;

    const word = anchorEl.dataset.word || anchorEl.textContent.trim();
    const lineIdx = parseInt(anchorEl.dataset.lineIdx || '-1', 10);
    const key = exactWordKey(word);
    const lKey = looseWordKey(word);
    const poet = state.poets[ctx.poetId];
    const index = ensurePoetWordIndex(ctx.poetId);
    const lineMap = ctx.lineWordMaps[lineIdx];

    let hi = '';
    let en = '';
    let roman = '';
    let note = '';

    const alignedLineEntry = lineMap && (lineMap.alignedMap.get(key) || lineMap.alignedLooseMap.get(lKey));
    if (alignedLineEntry) {
      hi = alignedLineEntry.hi;
      en = alignedLineEntry.en;
      roman = alignedLineEntry.roman;
    } else {
      const hiEntry = lineMap && (lineMap.hiMap.get(key) || lineMap.hiLooseMap.get(lKey));
      if (hiEntry) hi = hiEntry.meaning;
      const poetFallback = index.alignedGloss.get(key) || index.looseAlignedGloss.get(lKey);
      if (poetFallback) {
        if (!hi) hi = poetFallback.hi;
        en = poetFallback.en;
        roman = poetFallback.roman;
        note = hiEntry ? 'English & Roman matched from this poet’s aligned glossary.' : 'Matched from this poet’s aligned glossary.';
      }
    }

    const lineTr = ctx.lineTranslations[lineIdx] || {};
    const needLineFallback = !hi || !en;

    if (state.activeWordEl) state.activeWordEl.classList.remove('active-word');
    state.activeWordEl = anchorEl;
    anchorEl.classList.add('active-word');

    el.wpDev.textContent = cleanWordToken(word) || word;
    if (roman) {
      el.wpRoman.textContent = roman;
      el.wpRoman.hidden = false;
    } else {
      el.wpRoman.hidden = true;
    }
    if (el.wpSplit) el.wpSplit.hidden = true;

    el.wpHiRow.hidden = !hi;
    el.wpHi.textContent = hi;
    el.wpEnRow.hidden = !en;
    el.wpEn.textContent = en;

    if (note) {
      el.wpNote.textContent = note;
      el.wpNote.hidden = false;
    } else if (!hi && !en) {
      el.wpNote.textContent = 'No individual word gloss in this entry; showing line meaning below.';
      el.wpNote.hidden = false;
    } else {
      el.wpNote.hidden = true;
    }

    if (needLineFallback && (lineTr.hi || lineTr.en)) {
      el.wpLineHi.textContent = lineTr.hi || '';
      el.wpLineHi.hidden = !lineTr.hi;
      el.wpLineEn.textContent = lineTr.en || '';
      el.wpLineEn.hidden = !lineTr.en;
      el.wpLine.hidden = false;
    } else {
      el.wpLine.hidden = true;
    }

    const count = index.counts.get(key) || index.looseCounts.get(lKey) || 0;
    if (count > 0 && poet) {
      el.wpFreq.textContent = `Appears ${count} time${count === 1 ? '' : 's'} in ${poet.name_en}`;
      el.wpFreq.hidden = false;
    } else {
      el.wpFreq.hidden = true;
    }

    el.wordPopover.hidden = false;
    positionWordPopover(anchorEl);
    focusElement(el.wpClose || getFocusable(el.wordPopover)[0]);
  }

  function escapeHTML(str) {
    if (!str) return '';
    return str
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#039;');
  }

  function formatCommentaryMarkdown(md) {
    let out = escapeHTML(md);
    out = out.replace(/^### (.*$)/gim, '<h4 style="font-size: 1.15rem; color: var(--gold-primary); margin: 1.25rem 0 0.5rem;">$1</h4>');
    out = out.replace(/\*\*(.*?)\*\*/gim, '<strong>$1</strong>');
    out = out.replace(/\n\n/g, '<br><br>');
    return out;
  }

  function updateSidebarToggleButton() {
    if (!el.sidebarToggleBtn) return;
    const isMobile = window.innerWidth <= 850;
    const drawerOpen = Boolean(el.sidebar && el.sidebar.classList.contains('mobile-open'));
    const expanded = isMobile ? drawerOpen : !state.sidebarCollapsed;
    const label = isMobile
      ? (expanded ? 'रचना सूची बंद करें' : 'रचना सूची खोलें')
      : (expanded ? 'रचना सूची छिपाएं' : 'रचना सूची दिखाएं');
    el.sidebarToggleBtn.setAttribute('aria-expanded', expanded ? 'true' : 'false');
    el.sidebarToggleBtn.title = label;
    el.sidebarToggleBtn.setAttribute('aria-label', label);
  }

  function applySidebarCollapsed() {
    const collapsed = Boolean(state.sidebarCollapsed);
    if (el.sidebar) el.sidebar.classList.toggle('collapsed', collapsed);
    if (el.poetWorkspace) el.poetWorkspace.classList.toggle('sidebar-collapsed', collapsed);
    document.body.classList.toggle('sidebar-collapsed', collapsed);
    updateSidebarToggleButton();
  }

  function setSidebarCollapsed(collapsed, persist) {
    const active = document.activeElement;
    const focusInsideSidebar = Boolean(el.sidebar && active && (
      active === el.sidebar ||
      (typeof el.sidebar.contains === 'function' && el.sidebar.contains(active))
    ));
    state.sidebarCollapsed = Boolean(collapsed);
    if (persist !== false) {
      try {
        localStorage.setItem(PREF_SIDEBAR_COLLAPSED_KEY, state.sidebarCollapsed ? '1' : '0');
      } catch (_) { /* storage unavailable */ }
    }
    applySidebarCollapsed();
    if (state.sidebarCollapsed && focusInsideSidebar && el.sidebarToggleBtn && el.sidebarToggleBtn.focus) {
      try { el.sidebarToggleBtn.focus({ preventScroll: true }); } catch (_) {
        try { el.sidebarToggleBtn.focus(); } catch (__) {}
      }
    }
  }

  function handleSidebarToggleClick() {
    if (window.innerWidth <= 850) {
      if (el.sidebar && el.sidebar.classList.contains('mobile-open')) closeMobileSidebar();
      else openMobileSidebar();
    } else {
      setSidebarCollapsed(!state.sidebarCollapsed);
    }
  }

  function getSidebarFocusable() {
    if (!el.sidebar || typeof el.sidebar.querySelectorAll !== 'function') return [];
    try {
      return Array.from(el.sidebar.querySelectorAll(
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

  function openMobileSidebar() {
    if (window.innerWidth > 850) return;
    state.lastFocusBeforeDrawer = document.activeElement || null;
    state.mobileDrawerOpen = true;
    if (el.sidebar) {
      el.sidebar.classList.add('mobile-open');
      el.sidebar.setAttribute('role', 'dialog');
      el.sidebar.setAttribute('aria-modal', 'true');
      el.sidebar.setAttribute('aria-label', 'रचना सूची');
    }
    if (el.sidebarBackdrop) el.sidebarBackdrop.classList.add('active');
    document.body.classList.add('drawer-open');
    updateSidebarToggleButton();
    const focusTarget = el.sidebarCloseBtn || el.sidebarSearchInput;
    if (focusTarget && focusTarget.focus) {
      setTimeout(() => {
        try { focusTarget.focus({ preventScroll: true }); } catch (_) { try { focusTarget.focus(); } catch (__) {} }
      }, 30);
    }
  }

  function closeMobileSidebar() {
    const wasOpen = Boolean(state.mobileDrawerOpen ||
      (el.sidebar && el.sidebar.classList.contains('mobile-open')));
    if (el.sidebar) {
      el.sidebar.classList.remove('mobile-open');
      el.sidebar.removeAttribute('role');
      el.sidebar.removeAttribute('aria-modal');
      el.sidebar.removeAttribute('aria-label');
    }
    if (el.sidebarBackdrop) el.sidebarBackdrop.classList.remove('active');
    document.body.classList.remove('drawer-open');
    state.mobileDrawerOpen = false;
    updateSidebarToggleButton();
    if (wasOpen && state.lastFocusBeforeDrawer && typeof state.lastFocusBeforeDrawer.focus === 'function') {
      try { state.lastFocusBeforeDrawer.focus({ preventScroll: true }); } catch (_) {
        try { state.lastFocusBeforeDrawer.focus(); } catch (__) {}
      }
    }
    state.lastFocusBeforeDrawer = null;
  }

  function toggleBookmark(uid) {
    if (!uid) return;
    if (state.bookmarks.has(uid)) {
      state.bookmarks.delete(uid);
      showToast('पसंदीदा सूची से हटाया गया');
    } else {
      state.bookmarks.add(uid);
      showToast('★ पसंदीदा सूची में जोड़ा गया!');
    }
    try {
      localStorage.setItem('mystic_bookmarks', JSON.stringify(Array.from(state.bookmarks)));
    } catch (_) { /* storage unavailable */ }

    if (state.currentUid === uid && el.bookmarkToggleBtn) {
      const isBookmarked = state.bookmarks.has(uid);
      el.bookmarkToggleBtn.textContent = isBookmarked ? '★' : '☆';
      el.bookmarkToggleBtn.style.color = isBookmarked ? 'var(--gold-primary)' : 'inherit';
      el.bookmarkToggleBtn.title = isBookmarked ? 'पसंदीदा से हटाएं' : 'पसंदीदा में जोड़ें';
    }
    updateTocBookmarkButton();

    if (state.currentPoet && el.kafiList) {
      renderSidebarList();
      if (state.sidebarMode === 'works') renderSidebarTabs(state.poets[state.currentPoet]);
    }
  }



  function navigateRandomItem(poetId, item) {
    if (!item) return;
    const toc = Array.isArray(item.composition_toc) ? item.composition_toc : [];
    if (toc.length > 1) {
      const chosen = toc[Math.floor(Math.random() * toc.length)];
      window.location.hash = compositionHash(poetId, item, chosen.index);
    } else {
      window.location.hash = workHash(poetId, item);
    }
  }

  function attachEventListeners() {
    if (el.brandHeader) {
      el.brandHeader.addEventListener('click', () => {
        window.location.hash = '#/';
      });
    }

    if (el.navHubBtn) {
      el.navHubBtn.addEventListener('click', () => {
        window.location.hash = '#/';
      });
    }

    if (el.sidebarBackToHub) {
      el.sidebarBackToHub.addEventListener('click', () => {
        window.location.hash = '#/';
      });
    }

    if (el.welcomeStatsRow) {
      el.welcomeStatsRow.addEventListener('click', (e) => {
        const target = e.target;
        const statBtn = target && typeof target.closest === 'function'
          ? target.closest('[data-stat-action]')
          : null;
        if (!statBtn) return;
        const action = statBtn.getAttribute('data-stat-action') ||
          (statBtn.dataset && statBtn.dataset.statAction) || '';
        handleLandingStatAction(action);
      });
    }

    if (el.themeBtn) el.themeBtn.addEventListener('click', toggleTheme);

    if (el.sidebarToggleBtn) {
      el.sidebarToggleBtn.addEventListener('click', handleSidebarToggleClick);
    }

    if (el.sidebarCollapseBtn) {
      el.sidebarCollapseBtn.addEventListener('click', () => setSidebarCollapsed(true));
    }
    if (el.sidebarCloseBtn) el.sidebarCloseBtn.addEventListener('click', closeMobileSidebar);
    if (el.sidebarBackdrop) el.sidebarBackdrop.addEventListener('click', closeMobileSidebar);

    if (el.sidebarJumpForm) {
      el.sidebarJumpForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const value = el.sidebarJumpInput ? el.sidebarJumpInput.value : '';
        jumpToSidebarNumber(value);
      });
    }

    if (el.sidebarSearchClear) {
      el.sidebarSearchClear.addEventListener('click', () => {
        scheduleSidebarSearch('', true);
        if (el.sidebarSearchInput && el.sidebarSearchInput.focus) el.sidebarSearchInput.focus();
      });
    }

    if (el.kafiList) {
      el.kafiList.addEventListener('scroll', () => {
        clearTimeout(state.sidebarScrollTimer);
        state.sidebarScrollTimer = setTimeout(() => {
          state.sidebarScrollTimer = null;
          saveSidebarScrollOnly();
        }, 160);
      }, { passive: true });
    }

    window.addEventListener('resize', () => {
      if (window.innerWidth > 850) closeMobileSidebar();
      applySidebarCollapsed();
      updateSidebarToggleButton();
      hideWordPopover();
      if (state.currentRouteType === 'poet' && state.poetView === 'work') updateReaderScrollSpy();
    });

    // Reader scroll: progress bar, scroll-spy, toolbar auto-hide, and per-route scroll save
    window.addEventListener('scroll', () => {
      if (state.currentRouteType !== 'poet' || state.poetView !== 'work') return;
      updateReaderScrollSpy();
      updateReaderToolbarVisibility();
      scheduleReaderScrollSave();
    }, { passive: true });

    if (el.readerToolbar) {
      el.readerToolbar.addEventListener('focusin', () => setReaderToolbarHidden(false));
    }
    if (el.readerMobileBar) {
      el.readerMobileBar.addEventListener('focusin', () => setReaderMobileBarHidden(false));
    }

    // Clickable words inside original text and gloss cards
    if (el.poemView) {
      el.poemView.addEventListener('click', (e) => {
        const lineBtn = e.target && typeof e.target.closest === 'function'
          ? e.target.closest('.line-anchor-btn')
          : null;
        if (lineBtn) {
          e.preventDefault();
          const n = parseInt(lineBtn.dataset ? lineBtn.dataset.lineNumber : lineBtn.getAttribute('data-line-number'), 10);
          if (Number.isFinite(n) && n > 0) {
            focusReaderLine(n, { updateUrl: true });
            showToast(`पंक्ति ${n} का लिंक अपडेट हुआ`);
          }
          return;
        }
        const wordEl = e.target.closest('.g-word');
        if (wordEl && el.poemView.contains(wordEl)) {
          e.stopPropagation();
          showWordPopover(wordEl);
        }
      });
      el.poemView.addEventListener('keydown', (e) => {
        if (e.key !== 'Enter' && e.key !== ' ') return;
        const wordEl = e.target.closest('.g-word');
        if (wordEl && el.poemView.contains(wordEl)) {
          e.preventDefault();
          showWordPopover(wordEl);
        }
      });
    }

    if (el.wpClose) {
      el.wpClose.addEventListener('click', (e) => {
        e.stopPropagation();
        hideWordPopover();
      });
    }

    if (el.shortcutsHelpBtn) {
      el.shortcutsHelpBtn.addEventListener('click', () => {
        if (isShortcutsDialogOpen()) closeShortcutsDialog();
        else openShortcutsDialog();
      });
    }
    if (el.shortcutsCloseBtn) {
      el.shortcutsCloseBtn.addEventListener('click', closeShortcutsDialog);
    }
    if (el.shortcutsDialog) {
      el.shortcutsDialog.addEventListener('click', (e) => {
        if (e.target === el.shortcutsDialog) closeShortcutsDialog();
      });
    }

    document.addEventListener('click', (e) => {
      if (!el.wordPopover || el.wordPopover.hidden) return;
      if (!el.wordPopover.contains(e.target) && !e.target.closest('.g-word')) {
        hideWordPopover();
      }
    });

    // Hub search form -> dedicated search results page
    if (el.hubSearchForm) {
      el.hubSearchForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const q = ((el.hubSearchInput && el.hubSearchInput.value) || '').trim();
        const hash = buildSearchHash(q, '', '');
        if (window.location.hash === hash) handleRoute();
        else window.location.hash = hash;
      });
    }

    // Desktop header search form -> dedicated search results page
    if (el.headerSearchForm) {
      el.headerSearchForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const q = ((el.searchInput && el.searchInput.value) || '').trim();
        if (!q) return;
        const poetFilter = state.currentPoet && state.currentRouteType === 'poet' ? state.currentPoet : '';
        const hash = buildSearchHash(q, poetFilter, '');
        if (window.location.hash === hash) handleRoute();
        else window.location.hash = hash;
      });
    }

    // Desktop header search input: filters sidebar inside a poet workspace (debounced).
    if (el.searchInput) {
      el.searchInput.addEventListener('input', (e) => {
        if (state.currentPoet && state.currentRouteType === 'poet') {
          scheduleSidebarSearch(e.target.value);
        }
      });
    }

    // Sidebar search (debounced; immediate when cleared)
    if (el.sidebarSearchInput) {
      el.sidebarSearchInput.addEventListener('input', (e) => {
        scheduleSidebarSearch(e.target.value);
      });
    }

    // Keyboard shortcuts: dialog/popover traps, / and Ctrl/Cmd+K search, ? help, Esc close
    function focusGlobalSearch() {
      if (state.currentRouteType === 'hub' && el.hubSearchInput) {
        el.hubSearchInput.focus();
      } else if (state.currentRouteType === 'poet' && state.currentPoet) {
        if (window.innerWidth <= 850) {
          openMobileSidebar();
          if (el.sidebarSearchInput) setTimeout(() => focusElement(el.sidebarSearchInput), 120);
        } else if (el.searchInput) {
          el.searchInput.focus();
        }
      } else {
        const pageSearch = document.getElementById('search-page-input');
        if (pageSearch) pageSearch.focus();
        else if (el.searchInput) el.searchInput.focus();
      }
    }

    window.addEventListener('keydown', (e) => {
      if (isShortcutsDialogOpen()) {
        if (e.key === 'Escape') {
          e.preventDefault();
          closeShortcutsDialog();
          return;
        }
        if (e.key === 'Tab') {
          trapFocus(el.shortcutsDialog, e);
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
          trapFocus(el.wordPopover, e);
          return;
        }
        return;
      }
      if (e.key === 'Tab' && state.mobileDrawerOpen) {
        const focusable = getSidebarFocusable();
        if (focusable.length) {
          const first = focusable[0];
          const last = focusable[focusable.length - 1];
          const active = document.activeElement;
          const insideSidebar = Boolean(el.sidebar && active && (
            active === el.sidebar ||
            (typeof el.sidebar.contains === 'function' && el.sidebar.contains(active))
          ));
          if (e.shiftKey && (active === first || !insideSidebar)) {
            e.preventDefault();
            if (last.focus) last.focus();
          } else if (!e.shiftKey && (active === last || !insideSidebar)) {
            e.preventDefault();
            if (first.focus) first.focus();
          }
        }
        return;
      }
      if (e.key === 'Escape') {
        if (el.sidebar && el.sidebar.classList.contains('mobile-open')) {
          closeMobileSidebar();
          return;
        }
        if (state.sidebarSearchTimer) {
          clearTimeout(state.sidebarSearchTimer);
          state.sidebarSearchTimer = null;
        }
        return;
      }
      if ((e.ctrlKey || e.metaKey) && !e.altKey && String(e.key || '').toLowerCase() === 'k') {
        e.preventDefault();
        focusGlobalSearch();
        return;
      }
      if (isEditableTarget(document.activeElement)) return;
      if (e.key === '?') {
        if (e.ctrlKey || e.metaKey || e.altKey) return;
        e.preventDefault();
        openShortcutsDialog();
        return;
      }
      if (e.key !== '/') return;
      e.preventDefault();
      focusGlobalSearch();
    });

    // Back to top button
    if (el.backToTopBtn) {
      const updateBackToTop = () => {
        el.backToTopBtn.classList.toggle('show', window.scrollY > 600);
      };
      window.addEventListener('scroll', updateBackToTop, { passive: true });
      updateBackToTop();
      el.backToTopBtn.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: smoothBehavior() });
      });
    }

    // Random Work Button
    if (el.randomBtn) {
      el.randomBtn.addEventListener('click', () => {
        if (state.currentRouteType === 'hub' || !state.currentPoet) {
          const pIds = POET_ORDER.length ? POET_ORDER : Object.keys(state.poets);
          const chosenPoet = pIds[Math.floor(Math.random() * pIds.length)];
          ensureManifestLoaded(chosenPoet).then(manifest => {
            if (!manifest || !manifest.length) return;
            const randomItem = manifest[Math.floor(Math.random() * manifest.length)];
            navigateRandomItem(chosenPoet, randomItem);
          }).catch(err => showToast(err && err.message ? err.message : 'रचना लोड नहीं हो सकी'));
        } else {
          const list = getFilteredManifest();
          const source = list.length ? list : (state.poets[state.currentPoet].manifest || []);
          if (source.length > 0) {
            const randomItem = source[Math.floor(Math.random() * source.length)];
            navigateRandomItem(state.currentPoet, randomItem);
          }
        }
      });
    }

    // Welcome Random Button
    const welcomeRand = document.getElementById('welcome-random-btn');
    if (welcomeRand) {
      welcomeRand.addEventListener('click', () => {
        if (el.randomBtn) el.randomBtn.click();
      });
    }

    // Bookmark Toggle Button
    if (el.bookmarkToggleBtn) {
      el.bookmarkToggleBtn.addEventListener('click', () => {
        if (state.currentUid) toggleBookmark(state.currentUid);
      });
    }

    // Bookmarks View Button -> cross-poet bookmarks page
    if (el.bookmarksBtn) {
      el.bookmarksBtn.addEventListener('click', () => {
        const hash = '#/bookmarks';
        if (window.location.hash === hash) handleRoute();
        else window.location.hash = hash;
      });
    }

    // Copy Poem / Composition Button
    if (el.copyPoemBtn) {
      el.copyPoemBtn.addEventListener('click', () => {
        if (!state.currentUid) return;
        const poetObj = state.poets[state.currentPoet];
        const data = state.currentDisplayData || (poetObj && poetObj.data && poetObj.data[state.currentUid]);
        if (!data) return;

        let lines = Array.isArray(data.lines) ? data.lines : [];
        if (!lines.length && Array.isArray(data.stanzas)) {
          lines = data.stanzas.flatMap(s => (s.lines || []).map(l => l.original || ''));
        }
        if (!lines.length && Array.isArray(data.original_verses)) lines = data.original_verses;
        const sourceUrl = window.location.href;
        const textToCopy = `【${data.title}】\nरचयिता: ${data.poet_name || 'महाकवि'}\n\n[मूल रचना]\n${lines.join('\n')}\n\n[काव्यानुवाद]\n${data.hindi_translation || data.translation_hindi || ''}\n\n[English Translation]\n${data.english_translation || data.translation_english || ''}\n\nस्रोत: रहस्यवादी काव्य महाकोश (${sourceUrl})`;

        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(textToCopy).then(() => {
            showToast('सम्पूर्ण रचना क्लिपबोर्ड पर कॉपी हो गई!');
          }).catch(() => {
            showToast('कॉपी करने में त्रुटि हुई');
          });
        } else {
          showToast('क्लिपबोर्ड उपलब्ध नहीं है');
        }
      });
    }

    // Reader toolbar utilities (Phase 3)
    if (el.copyLinkBtn) {
      el.copyLinkBtn.addEventListener('click', () => {
        copyReaderDeepLink();
      });
    }
    if (el.compactModeToggle) {
      el.compactModeToggle.addEventListener('click', toggleCompactMode);
    }
    if (el.readerThemeBtn) {
      el.readerThemeBtn.addEventListener('click', toggleTheme);
    }
    if (el.readerNavBtns && el.readerNavBtns.length) {
      el.readerNavBtns.forEach(btn => {
        btn.addEventListener('click', () => {
          const sectionId = sectionIdForNavButton(btn);
          if (sectionId) jumpToReaderSection(sectionId);
        });
      });
    }
    if (el.readerSectionSelect) {
      el.readerSectionSelect.addEventListener('change', () => {
        if (el.readerSectionSelect.value) jumpToReaderSection(el.readerSectionSelect.value);
      });
    }
    if (el.sectionToggleBtns && el.sectionToggleBtns.length) {
      el.sectionToggleBtns.forEach(btn => {
        btn.addEventListener('click', () => {
          const sectionId = sectionIdForToggleButton(btn);
          if (sectionId) toggleSectionCollapse(sectionId, true);
        });
      });
    }

    // Font Scaling (persisted)
    if (el.fontIncBtn) {
      el.fontIncBtn.addEventListener('click', () => {
        if (state.fontScale < 1.35) setFontScale(state.fontScale + 0.08);
      });
    }
    if (el.fontDecBtn) {
      el.fontDecBtn.addEventListener('click', () => {
        if (state.fontScale > 0.8) setFontScale(state.fontScale - 0.08);
      });
    }

    // View Mode Tabs (All / Verses / Gloss / Trans) with roving tabindex
    if (el.viewModeTabs && el.viewModeTabs.length) {
      const tabs = Array.from(el.viewModeTabs);
      tabs.forEach((tab, index) => {
        tab.addEventListener('click', () => {
          applyViewMode(tab.dataset.mode);
        });
        tab.addEventListener('keydown', (e) => {
          let nextIndex = -1;
          if (e.key === 'ArrowRight') nextIndex = (index + 1) % tabs.length;
          else if (e.key === 'ArrowLeft') nextIndex = (index - 1 + tabs.length) % tabs.length;
          else if (e.key === 'Home') nextIndex = 0;
          else if (e.key === 'End') nextIndex = tabs.length - 1;
          else return;
          e.preventDefault();
          const target = tabs[nextIndex];
          applyViewMode(target.dataset.mode);
          focusElement(target);
        });
      });
    }
  }

  // Public API for inline onclick handlers / compatibility
  window.appAPI = {
    setGenreFilter: function (genreId) {
      if (!state.currentPoet) return;
      const hash = genreHash(state.currentPoet, genreId);
      if (window.location.hash === hash) handleRoute();
      else window.location.hash = hash;
    },
    setSidebarFilter: function (filter) {
      if (!state.currentPoet) return;
      const poet = state.poets[state.currentPoet];
      state.currentFilter = resolveValidFilter(poet, filter);
      state.searchQuery = '';
      state.sidebarLimit = SIDEBAR_BATCH;
      state.pendingSidebarScroll = 0;
      syncSidebarSearchUI(poet);
      saveSidebarState();
      syncPoetLandingUrl();
      renderSidebarTabs(poet);
      renderSidebarList({ resetScroll: true });
    },
    setSidebarSearch: function (value, immediate) {
      scheduleSidebarSearch(value === undefined ? '' : value, immediate !== false);
    },
    loadMoreSidebar: function () {
      const batch = state.sidebarMode === 'collection' ? COLLECTION_BATCH : SIDEBAR_BATCH;
      state.sidebarLimit = Math.max(batch, Number(state.sidebarLimit) || batch) + batch;
      saveSidebarState();
      renderSidebarList();
    },
    jumpToSidebarNumber: jumpToSidebarNumber,
    setSidebarCollapsed: setSidebarCollapsed,
    openMobileSidebar: openMobileSidebar,
    closeMobileSidebar: closeMobileSidebar,
    applyViewMode: applyViewMode,
    setFontScale: setFontScale,
    focusReaderLine: focusReaderLine,
    copyReaderDeepLink: copyReaderDeepLink,
    toggleCompactMode: toggleCompactMode,
    applyCompactMode: applyCompactMode,
    toggleSectionCollapse: toggleSectionCollapse,
    jumpToReaderSection: jumpToReaderSection,
    handleRoute: handleRoute,
    ensureWorkLoaded: ensureWorkLoaded,
    buildLineTranslations: buildLineTranslations,
    renderPoemReader: renderPoemReader
  };

  function init() {
    if (el.wordPopover) el.wordPopover.hidden = true;
    if (el.shortcutsDialog) el.shortcutsDialog.hidden = true;
    if (el.shortcutsHelpBtn) el.shortcutsHelpBtn.setAttribute('aria-expanded', 'false');
    applyTheme(state.theme);
    setFontScale(state.fontScale, false);
    syncViewModeTabs();
    applyCompactMode(state.compactMode, false);
    applyCollapsedSections();
    applySidebarCollapsed();
    renderHubStatic();
    if (el.hubPoetsGrid) el.hubPoetsGrid.dataset.rendered = '1';
    attachEventListeners();
    window.addEventListener('hashchange', handleRoute);
    handleRoute();
  }

  document.addEventListener('DOMContentLoaded', init);

})();
