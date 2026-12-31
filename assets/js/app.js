/**
 * Mystic Poetry Heritage Hub (रहस्यवादी काव्य महाकोश)
 * Multi-Poet Trilingual Master Edition:
 * - Baba Bulleh Shah (351 Masterpieces)
 * - Sant Ravidas Ji (208 Masterpieces)
 * - Baba Sheikh Farid (134 Masterpieces)
 * - Sant Mirabai (418 Masterpieces)
 * - Sant Kabir Das (563 Masterpieces)
 * - Sant Saami (18 chapters / 2,238 verified slokas; lazy-loaded)
 * Total: Dynamic Canonical Archive (1,674 canonical works + Saami chapters)
 */

(function () {
  'use strict';

  // Application State
  const state = {
    currentPoet: null, // null (Hub), 'bulleh-shah', 'sant-ravidas'
    currentUid: null,
    currentFilter: 'all',
    searchQuery: '',
    viewMode: 'all', // 'all', 'verses', 'gloss', 'trans'
    fontScale: 1.0,
    theme: localStorage.getItem('mystic_theme') || 'dark',
    bookmarks: new Set(JSON.parse(localStorage.getItem('mystic_bookmarks') || '[]')),
    currentPoemContext: null,
    poetWordIndex: {},
    activeWordEl: null,
    
    // Data stores
    poets: {
      'bulleh-shah': {
        id: 'bulleh-shah',
        name: 'बाबा बुल्ले शाह',
        name_en: 'Baba Bulleh Shah',
        emblem: 'ब',
        total: 351,
        color: 'var(--gold-primary)',
        manifest: window.BULLEH_SHAH_MANIFEST || [],
        data: window.BULLEH_SHAH_DATA || {},
        tabs: [
          { id: 'all', label: 'सभी (351)' },
          { id: 'kafi', label: 'काफ़ियां (160)' },
          { id: 'dohre', label: 'दोहरे (56)' },
          { id: 'baranmah', label: 'बारहमाह (12)' },
          { id: 'athwara', label: 'अठवारा (7)' },
          { id: 'gandhan', label: 'गन्धां (40)' },
          { id: 'siharfian', label: 'सीहरफ़ियां (76)' },
          { id: 'bookmarks', label: '★ पसंदीदा' }
        ]
      },
      'sant-ravidas': {
        id: 'sant-ravidas',
        name: 'संत शिरोमणि रविदास जी',
        name_en: 'Sant Ravidas Ji',
        emblem: 'र',
        total: 208,
        color: 'var(--ravidas-text)',
        manifest: window.RAVIDAS_MANIFEST || [],
        data: window.RAVIDAS_DATA || {},
        tabs: [
          { id: 'all', label: 'सभी (208)' },
          { id: 'shabad', label: 'आदि ग्रंथ शब्द (40)' },
          { id: 'padaavali', label: 'अमर पद (117)' },
          { id: 'dohe', label: 'साखी दोहे (51)' },
          { id: 'bookmarks', label: '★ पसंदीदा' }
        ]
      },
      'sheikh-farid': {
        id: 'sheikh-farid',
        name: 'बाबा शेख फरीद',
        name_en: 'Baba Sheikh Farid',
        emblem: 'फ',
        total: 134,
        color: 'hsl(165, 80%, 42%)',
        manifest: window.FARID_MANIFEST || [],
        data: window.FARID_DATA || {},
        tabs: [
          { id: 'all', label: 'सभी (134)' },
          { id: 'salok', label: 'सलोक (130)' },
          { id: 'shabad', label: 'शब्द (4)' },
          { id: 'bookmarks', label: '★ पसंदीदा' }
        ]
      },
      'meerabai': {
        id: 'meerabai',
        name: 'संत शिरोमणि मीराबाई',
        name_en: 'Sant Mirabai',
        emblem: 'मी',
        total: 418,
        color: 'hsl(330, 85%, 60%)',
        manifest: window.MEERABAI_MANIFEST || [],
        data: window.MEERABAI_DATA || {},
        tabs: [
          { id: 'all', label: 'सभी (418)' },
          { id: 'padaavali', label: 'अमर पद (418)' },
          { id: 'bookmarks', label: '★ पसंदीदा' }
        ]
      },
      'sant-kabir': {
        id: 'sant-kabir',
        name: 'संत कबीर दास',
        name_en: 'Sant Kabir Das',
        emblem: 'क',
        total: 563,
        color: 'hsl(215, 90%, 55%)',
        manifest: window.KABIR_MANIFEST || [],
        data: window.KABIR_DATA || {},
        tabs: [
          { id: 'all', label: 'सभी (563)' },
          { id: 'shabad', label: 'शब्द (150)' },
          { id: 'salok', label: 'सलोक (243 मूल + 2 परिशिष्ट)' },
          { id: 'doha', label: 'पूरक दोहे (84)' },
          { id: 'ramaini', label: 'रमैणी (7)' },
          { id: 'sakhi', label: 'साखी अंग (59)' },
          { id: 'pad', label: 'पद राग + परिशिष्ट (18)' },
          { id: 'bookmarks', label: '★ पसंदीदा' }
        ]
      },
      'saami': {
        id: 'saami',
        name: 'संत सामी (भाई चैनराई)',
        name_en: 'Sant Saami',
        emblem: 'सा',
        total: (window.SAAMI_MANIFEST || []).length,
        color: 'hsl(265, 78%, 65%)',
        manifest: window.SAAMI_MANIFEST || [],
        data: window.SAAMI_DATA || {},
        chunkedByManifest: true,
        dataGlobal: 'SAAMI_DATA',
        tabs: [
          { id: 'all', label: `सभी अध्याय (${(window.SAAMI_MANIFEST || []).length})` },
          ...(window.SAAMI_MANIFEST || []).map(c => ({
            id: c.genre,
            label: `${String(c.genre_label || c.genre).split(' (')[0]} (${c.sloka_count || 0})`
          })),
          { id: 'bookmarks', label: '★ पसंदीदा' }
        ]
      }
    },
    loadingPromises: {}
  };


  // DOM Elements
  const el = {
    // Views
    hubView: document.getElementById('hub-view'),
    poetWorkspace: document.getElementById('poet-workspace-view'),
    welcomeView: document.getElementById('welcome-hero-view'),
    poemView: document.getElementById('poem-reader-view'),
    
    // Header
    brandHeader: document.getElementById('brand-header-link'),
    headerEmblem: document.getElementById('header-emblem'),
    headerMainTitle: document.getElementById('header-main-title'),
    headerSubTitle: document.getElementById('header-sub-title'),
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
    
    // Hub specific
    hubSearchInput: document.getElementById('hub-search-input'),
    hubSearchResults: document.getElementById('hub-search-results'),
    
    // Sidebar inside poet workspace
    sidebarPoetEmblem: document.getElementById('sidebar-poet-emblem'),
    sidebarPoetName: document.getElementById('sidebar-poet-name'),
    sidebarBackToHub: document.getElementById('sidebar-back-to-hub'),
    sidebarTabsContainer: document.getElementById('sidebar-tabs-container'),
    sidebarSearchInput: document.getElementById('sidebar-search-input'),
    filteredCountBadge: document.getElementById('filtered-count-badge'),
    kafiList: document.getElementById('kafi-list-container'),
    
    // Poem Reader
    poemGenreBadge: document.getElementById('poem-genre-badge'),
    poemRagaBadge: document.getElementById('poem-raga-badge'),
    poemIndexBadge: document.getElementById('poem-index-badge'),
    poemTitleDev: document.getElementById('poem-title-dev'),
    poemTitleEn: document.getElementById('poem-title-en'),
    poemOriginalContainer: document.getElementById('poem-original-text-container'),
    poemVersesContainer: document.getElementById('poem-verses-container'),
    poemTransHindi: document.getElementById('poem-trans-hindi'),
    poemTransEnglish: document.getElementById('poem-trans-english'),
    poemCommentary: document.getElementById('poem-commentary-content'),
    prevPoemBtn: document.getElementById('nav-prev-poem-btn'),
    nextPoemBtn: document.getElementById('nav-next-poem-btn'),
    returnHubBtn: document.getElementById('nav-return-hub-btn'),
    copyPoemBtn: document.getElementById('copy-poem-btn'),
    bookmarkToggleBtn: document.getElementById('bookmark-toggle-btn'),
    fontDecBtn: document.getElementById('font-decrease'),
    fontIncBtn: document.getElementById('font-increase'),
    
    // Toast & Word Popover
    toast: document.getElementById('toast-notification'),
    toastMsg: document.getElementById('toast-message'),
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

  // Initialize Application
  function init() {
    applyTheme(state.theme);
    attachEventListeners();
    window.addEventListener('hashchange', handleRoute);
    handleRoute();
  }

  // Theme Management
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
  }

  function toggleTheme() {
    applyTheme(state.theme === 'dark' ? 'light' : 'dark');
  }

  // Toast Notification
  let toastTimer = null;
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

  // Routing Management
  function handleRoute() {
    const hash = window.location.hash || '';

    // Hub Route: #, #/, or empty
    if (!hash || hash === '#' || hash === '#/') {
      showHubView();
      return;
    }

    // Match /bulleh-shah/ or /sant-ravidas/ routes
    if (hash.startsWith('#/bulleh-shah')) {
      state.currentPoet = 'bulleh-shah';
      const sub = hash.replace('#/bulleh-shah', '').replace(/^\//, '');
      showPoetWorkspace('bulleh-shah');
      if (!sub) {
        showPoetWelcome();
      } else {
        resolveWorkRoute('bulleh-shah', sub);
      }
      return;
    }

    if (hash.startsWith('#/sant-ravidas')) {
      state.currentPoet = 'sant-ravidas';
      const sub = hash.replace('#/sant-ravidas', '').replace(/^\//, '');
      showPoetWorkspace('sant-ravidas');
      if (!sub) {
        showPoetWelcome();
      } else {
        resolveWorkRoute('sant-ravidas', sub);
      }
      return;
    }

    if (hash.startsWith('#/sheikh-farid')) {
      state.currentPoet = 'sheikh-farid';
      const sub = hash.replace('#/sheikh-farid', '').replace(/^\//, '');
      showPoetWorkspace('sheikh-farid');
      if (!sub) {
        showPoetWelcome();
      } else {
        resolveWorkRoute('sheikh-farid', sub);
      }
      return;
    }

    if (hash.startsWith('#/meerabai')) {
      state.currentPoet = 'meerabai';
      const sub = hash.replace('#/meerabai', '').replace(/^\//, '');
      showPoetWorkspace('meerabai');
      if (!sub) {
        showPoetWelcome();
      } else {
        resolveWorkRoute('meerabai', sub);
      }
      return;
    }

    if (hash.startsWith('#/sant-kabir')) {
      state.currentPoet = 'sant-kabir';
      const sub = hash.replace('#/sant-kabir', '').replace(/^\//, '');
      showPoetWorkspace('sant-kabir');
      if (!sub) {
        showPoetWelcome();
      } else {
        resolveWorkRoute('sant-kabir', sub);
      }
      return;
    }

    if (hash.startsWith('#/saami')) {
      state.currentPoet = 'saami';
      const sub = hash.replace('#/saami', '').replace(/^\//, '');
      showPoetWorkspace('saami');
      if (!sub) {
        showPoetWelcome();
      } else {
        resolveWorkRoute('saami', sub);
      }
      return;
    }

    // Legacy fallback for old Bulleh Shah hashes like #kafi-21, #dohre-5
    const legacyMatch = hash.match(/^#([a-zA-Z]+)-(\d+)$/);
    if (legacyMatch) {
      const g = legacyMatch[1];
      const id = legacyMatch[2];
      if (['kafi', 'dohre', 'baranmah', 'athwara', 'gandhan', 'siharfi', 'siharfian'].includes(g)) {
        window.location.hash = `#/bulleh-shah/${g}-${id}`;
        return;
      }
      if (['shabad', 'pada', 'padaavali', 'doha', 'dohe'].includes(g)) {
        window.location.hash = `#/sant-ravidas/${g}-${id}`;
        return;
      }
      if (['salok'].includes(g)) {
        window.location.hash = `#/sheikh-farid/${g}-${id}`;
        return;
      }
    }

    // Default to Hub
    showHubView();
  }

  function resolveWorkRoute(poetId, sub) {
    const poetObj = state.poets[poetId];
    if (!poetObj) return;

    // e.g. 'shabad-1', 'pada-3', 'doha-1', 'kafi-21'
    const match = sub.match(/^([a-zA-Z]+)-(\d+)$/);
    if (!match) {
      showPoetWelcome();
      return;
    }

    let genre = match[1].toLowerCase();
    const id = parseInt(match[2], 10);

    // Normalize genre alias
    if (genre === 'pada') genre = 'padaavali';
    if (genre === 'doha') genre = 'dohe';
    if (genre === 'siharfian') genre = 'siharfi';

    // Try finding matching item in manifest
    const manifestItem = (poetObj.manifest || []).find(m => {
      if (m.id !== id) return false;
      const mg = (m.genre || '').toLowerCase();
      return mg === genre || mg.startsWith(genre.slice(0, 4)) || (genre === 'siharfi' && mg === 'siharfian');
    });

    if (manifestItem && (poetObj.data[manifestItem.uid] || (poetObj.chunkedByManifest && manifestItem.data_url))) {
      loadWork(manifestItem.uid, false);
      return;
    }

    // Direct lookup fallbacks
    const candidateUids = [
      `${genre}_${id}`,
      `kabir_${genre}_${id}`,
      `kabir_shabad_${id}`,
      `kabir_salok_${id}`,
      `kabir_doha_${id}`,
      `kabir_ramaini_${id}`,
      `kabir_sakhi_${id}`,
      `kabir_pad_${id}`,
      `saami_ang_${String(id).padStart(2, '0')}_${genre}`,
      `saami_${genre}_${id}`,
      `farid_${genre}_${id}`,
      `farid_salok_${id}`,
      `farid_shabad_${id}`,
      `meerabai_${genre}_${id}`,
      `meerabai_pada_${id}`,
      `ravidas_${genre}_${id}`,
      `siharfi_${id}`,
      `siharfian_${id}`,
      `kafi_${id}`,
      String(id)
    ];

    for (const uid of candidateUids) {
      if (poetObj.data[uid]) {
        loadWork(uid, false);
        return;
      }
    }

    showPoetWelcome();
  }

  // View Display Functions
  function showHubView() {
    state.currentPoet = null;
    state.currentUid = null;
    state.currentPoemContext = null;
    hideWordPopover();
    document.body.removeAttribute('data-poet');
    closeMobileSidebar();
    
    el.hubView.style.display = 'flex';
    el.poetWorkspace.style.display = 'none';
    
    // Header adjustments
    el.headerEmblem.textContent = '✨';
    el.headerMainTitle.textContent = 'रहस्यवादी काव्य महाकोश';
    el.headerSubTitle.textContent = `Mystic Poetry Archive • ${(window.MYSTIC_POETS_HUB?.total_compositions || 1692).toLocaleString('en-US')} Masterpieces`;
    el.navHubBtn.style.display = 'none';
    el.poetSwitcherBtn.style.display = 'none';
    el.sidebarToggleBtn.style.display = 'none';
    
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  function showPoetWorkspace(poetId) {
    const poet = state.poets[poetId];
    if (!poet) return;

    document.body.setAttribute('data-poet', poetId);
    closeMobileSidebar();

    el.hubView.style.display = 'none';
    el.poetWorkspace.style.display = 'flex';
    
    // Header adjustments
    el.headerEmblem.textContent = poet.emblem;
    el.headerMainTitle.textContent = poet.name;
    el.headerSubTitle.textContent = `${poet.name_en} • ${poet.total} Masterpieces`;
    el.navHubBtn.style.display = 'inline-flex';
    el.sidebarToggleBtn.style.display = 'inline-flex';

    // Switcher button cycles to next poet
    const poetList = ['bulleh-shah', 'sant-ravidas', 'sheikh-farid', 'meerabai', 'sant-kabir', 'saami'];
    const currIdx = poetList.indexOf(poetId);
    const nextPoetId = poetList[(currIdx + 1) % poetList.length];
    const nextPoet = state.poets[nextPoetId];
    el.poetSwitcherBtn.style.display = 'inline-flex';
    el.poetSwitcherLabel.textContent = nextPoet.name;
    const switcherIcon = document.getElementById('poet-switcher-icon');
    if (switcherIcon) switcherIcon.textContent = nextPoet.emblem;
    el.poetSwitcherBtn.title = `अगले कवि पर जाएं: ${nextPoet.name} (${nextPoet.total} रचनाएं)`;
    el.poetSwitcherBtn.onclick = () => {
      window.location.hash = `#/${nextPoetId}/`;
    };

    // Sidebar poet banner
    el.sidebarPoetEmblem.textContent = poet.emblem;
    el.sidebarPoetName.textContent = poet.name;

    renderSidebarTabs(poet);
    renderSidebarList();
  }

  function showPoetWelcome() {
    state.currentUid = null;
    state.currentPoemContext = null;
    hideWordPopover();
    closeMobileSidebar();
    el.poemView.style.display = 'none';
    el.welcomeView.style.display = 'block';

    const poet = state.poets[state.currentPoet];
    if (!poet) return;

    const titleEl = document.getElementById('poet-welcome-title');
    const subEl = document.getElementById('poet-welcome-sub');
    const descEl = document.getElementById('poet-welcome-desc');
    const gridEl = document.getElementById('welcome-genres-grid');

    titleEl.textContent = `${poet.name} : सम्पूर्ण रचनावली`;
    subEl.textContent = `${poet.name_en} : Complete Trilingual Edition (${poet.total} Works)`;
    
    if (state.currentPoet === 'bulleh-shah') {
      descEl.innerHTML = `सूफी दर्शन के अमर प्रतीक <strong>हज़रत बाबा बुल्ले शाह (1680–1757)</strong> की समस्त 351 कालजयी रचनाओं का प्रामाणिक त्रिभाषी शोध संस्करण। इसमें 160 काफ़ियां, बारहमाह, अठवारा, 40 गन्धां, सीहरफ़ियां और 56 दोहरे सम्मिलित हैं।`;
    } else if (state.currentPoet === 'sant-ravidas') {
      descEl.innerHTML = `भक्ति आंदोलन के युगदृष्टा <strong>संत शिरोमणि रविदास जी (1377–1528)</strong> की समस्त 208 कालजयी रचनाओं का प्रामाणिक त्रिभाषी शोध संस्करण। इसमें श्री गुरु ग्रंथ साहिब जी के 40 शब्द, 117 अमर पद और 51 साखी दोहे सम्मिलित हैं।`;
    } else if (state.currentPoet === 'sheikh-farid') {
      descEl.innerHTML = `चिश्ती सूफी परंपरा के प्रकाश-स्तंभ और पंजाबी के आदि-कवि <strong>बाबा शेख फरीद (1173–1266)</strong> की समस्त 134 कालजयी रचनाओं का प्रामाणिक त्रिभाषी शोध संस्करण। इसमें श्री गुरु ग्रंथ साहिब जी के 130 सलोक और 4 पावन शब्द सम्मिलित हैं।`;
    } else if (state.currentPoet === 'meerabai') {
      descEl.innerHTML = `भक्ति आंदोलन की अमर प्रेमावतार <strong>संत शिरोमणि मीराबाई (1498–1547)</strong> की समस्त 418 कालजयी रचनाओं का प्रामाणिक त्रिभाषी शोध संस्करण। इसमें राजस्थानी, डिंगल और ब्रजभाषा के 418 अमर भक्ति पद सम्मिलित हैं।`;
    } else if (state.currentPoet === 'sant-kabir') {
      descEl.innerHTML = `15वीं सदी के महानतम निर्गुण संत और समाज-सुधारक <strong>संत कबीर दास (1398–1518)</strong> के 563 प्रकाशित कार्यों (1,746 रचनाओं) का प्रामाणिक त्रिभाषी शोध संस्करण। इसमें 150 आदि ग्रंथ शब्द, 243 मूल सलोक (239 कबीर-रचित तथा नामा/गुरु अमर दास/रविदास श्रेय-सहित) + 2 परिशिष्ट सलोक, 7 रमैणी, 59 साखी अंगों में 807 मुख्य साखियाँ (177 टिप्पणियाँ एवं 137 पाठांतर पृथक्), 17 पद रागों में 404 मुख्य पद + पद परिशिष्ट का 1 कार्य (49 अप्रतिरूप पद), तथा पूरक रूप में 84 प्रचलित दोहे (canonical कोर से बाहर) सम्मिलित हैं।`;
    } else if (state.currentPoet === 'saami') {
      const sm = window.SAAMI_MANIFEST || [];
      const totalSlokas = sm.reduce((acc, c) => acc + (c.sloka_count || 0), 0);
      const breakdown = sm.map(c => `${(c.genre_label || c.genre).split(' (')[0]} ${c.sloka_count || 0}`).join(', ');
      descEl.innerHTML = `सिंध के अमर त्रिमूर्ति वेदांती कवि <strong>संत सामी (भाई चैनराई, 1743–1850)</strong> के प्रमाणिक <em>सामी जा श्लोक</em> (मूल स्रोत: <em>san_0570</em>) का त्रिभाषी शोध संकलन। इसमें ${sm.length} अध्यायों के अंतर्गत ${totalSlokas} सत्यापित श्लोक (${breakdown}) शब्द-दर-शब्द अर्थ, क्लिक-शब्दार्थ पॉपअप, काव्यानुवाद व द्विभाषी व्याख्या सहित संकलित हैं। डेटा आवश्यकता पड़ने पर ही लोड (lazy-load) किया जाता है।`;
    }

    // Render genre highlights
    gridEl.innerHTML = poet.tabs
      .filter(t => t.id !== 'all' && t.id !== 'bookmarks')
      .map(t => `
        <div class="genre-highlight-card" onclick="window.appAPI.setGenreFilter('${t.id}')">
          <div class="genre-card-title">${t.label}</div>
          <p style="font-size: 0.82rem; color: var(--text-faint); margin-top: 0.25rem;">संग्रह देखने हेतु क्लिक करें</p>
        </div>
      `).join('');

    // Highlight active in sidebar
    document.querySelectorAll('.kafi-item').forEach(i => i.classList.remove('active'));
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  // Sidebar Tabs & List Rendering
  function renderSidebarTabs(poet) {
    el.sidebarTabsContainer.innerHTML = poet.tabs.map(t => `
      <button class="tab-btn ${state.currentFilter === t.id ? 'active' : ''}" data-filter="${t.id}">
        ${t.label}
      </button>
    `).join('');

    el.sidebarTabsContainer.querySelectorAll('.tab-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        el.sidebarTabsContainer.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        state.currentFilter = btn.dataset.filter;
        renderSidebarList();
      });
    });
  }

  function getFilteredManifest() {
    const poet = state.poets[state.currentPoet];
    if (!poet) return [];

    let list = poet.manifest;

    // Filter by genre
    if (state.currentFilter === 'bookmarks') {
      list = list.filter(item => state.bookmarks.has(item.uid));
    } else if (state.currentFilter !== 'all') {
      list = list.filter(item => item.genre === state.currentFilter);
    }

    // Filter by search query (folds Sindhi implosives so plain Hindi keyboards match)
    const q = foldSearchText(state.searchQuery.trim());
    if (q) {
      list = list.filter(item => {
        const titleMatch = foldSearchText(item.title || '').includes(q);
        const lineMatch = foldSearchText(item.first_line || '').includes(q);
        const idMatch = String(item.id) === q;
        const themeMatch = foldSearchText(item.theme || '').includes(q);
        return titleMatch || lineMatch || idMatch || themeMatch;
      });
    }

    return list;
  }

  function renderSidebarList() {
    const list = getFilteredManifest();
    el.filteredCountBadge.textContent = `${list.length} रचनाएं`;

    if (list.length === 0) {
      el.kafiList.innerHTML = `
        <li style="padding: 2.5rem 1rem; text-align: center; color: var(--text-faint); font-size: 0.9rem;">
          कोई रचना नहीं मिली।
        </li>
      `;
      return;
    }

    el.kafiList.innerHTML = list.map(item => {
      const isActive = item.uid === state.currentUid ? 'active' : '';
      const isBookmarked = state.bookmarks.has(item.uid);
      const genreLabel = item.genre_label || item.genre;
      
      return `
        <li class="kafi-item ${isActive}" data-uid="${item.uid}" id="item-${item.uid}">
          <div class="kafi-item-header">
            <span class="kafi-index"># ${item.id}</span>
            <span class="kafi-genre-pill">${genreLabel}</span>
          </div>
          <div class="kafi-item-title">${escapeHTML(item.title)}</div>
          <div class="kafi-item-firstline">${escapeHTML(item.first_line || '')}</div>
          ${isBookmarked ? '<span style="font-size:0.75rem; color:var(--gold-primary); margin-top:0.25rem;">★ पसंदीदा</span>' : ''}
        </li>
      `;
    }).join('');

    el.kafiList.querySelectorAll('.kafi-item').forEach(itemEl => {
      itemEl.addEventListener('click', () => {
        const uid = itemEl.dataset.uid;
        loadWork(uid, true);
        closeMobileSidebar();
      });
    });
  }

  function ensurePoetDataLoaded(poetId) {
    const poetObj = state.poets[poetId];
    if (!poetObj) return Promise.reject(new Error(`Unknown poet: ${poetId}`));
    if (poetObj.data && Object.keys(poetObj.data).length > 0) {
      return Promise.resolve(poetObj.data);
    }
    if (!poetObj.lazyDataUrl) {
      return Promise.resolve(poetObj.data || {});
    }
    if (state.loadingPromises[poetId]) {
      return state.loadingPromises[poetId];
    }

    el.poemView.style.display = 'none';
    el.welcomeView.style.display = 'block';
    const descEl = document.getElementById('poet-welcome-desc');
    if (descEl) descEl.innerHTML = 'डेटा लोड हो रहा है… कृपया प्रतीक्षा करें।';

    const p = new Promise((resolve, reject) => {
      const script = document.createElement('script');
      script.src = poetObj.lazyDataUrl;
      script.async = true;
      script.onload = () => {
        poetObj.data = window[poetObj.dataGlobal] || {};
        delete state.poetWordIndex[poetId];
        delete state.loadingPromises[poetId];
        resolve(poetObj.data);
      };
      script.onerror = () => {
        delete state.loadingPromises[poetId];
        script.remove();
        reject(new Error(`Failed to load ${poetObj.lazyDataUrl}`));
      };
      document.head.appendChild(script);
    });
    state.loadingPromises[poetId] = p;
    return p;
  }

  function ensureWorkLoaded(poetId, uid) {
    const poetObj = state.poets[poetId];
    if (!poetObj) return Promise.reject(new Error(`Unknown poet: ${poetId}`));
    if (poetObj.data && poetObj.data[uid]) {
      return Promise.resolve(poetObj.data[uid]);
    }
    if (!poetObj.chunkedByManifest) {
      return ensurePoetDataLoaded(poetId).then(() => poetObj.data[uid]);
    }
    const manifestItem = (poetObj.manifest || []).find(m => m.uid === uid);
    if (!manifestItem || !manifestItem.data_url) {
      return Promise.reject(new Error(`No chunk URL for ${poetId}:${uid}`));
    }
    const promiseKey = `${poetId}:${uid}`;
    if (state.loadingPromises[promiseKey]) {
      return state.loadingPromises[promiseKey];
    }

    el.poemView.style.display = 'none';
    el.welcomeView.style.display = 'block';
    const descEl = document.getElementById('poet-welcome-desc');
    if (descEl) descEl.innerHTML = 'अध्याय का डेटा लोड हो रहा है… कृपया प्रतीक्षा करें।';

    const p = new Promise((resolve, reject) => {
      const script = document.createElement('script');
      script.src = manifestItem.data_url;
      script.async = true;
      script.onload = () => {
        poetObj.data = window[poetObj.dataGlobal] || poetObj.data || {};
        delete state.poetWordIndex[poetId];
        delete state.loadingPromises[promiseKey];
        if (poetObj.data[uid]) {
          resolve(poetObj.data[uid]);
        } else {
          reject(new Error(`Chunk loaded without expected UID: ${uid}`));
        }
      };
      script.onerror = () => {
        delete state.loadingPromises[promiseKey];
        script.remove();
        reject(new Error(`Failed to load ${manifestItem.data_url}`));
      };
      document.head.appendChild(script);
    });
    state.loadingPromises[promiseKey] = p;
    return p;
  }

  function renderLazyLoadError(poetId, sub, retryUid = null) {
    el.poemView.style.display = 'none';
    el.welcomeView.style.display = 'block';
    const descEl = document.getElementById('poet-welcome-desc');
    if (descEl) {
      descEl.innerHTML = `रचनाओं का डेटा लोड नहीं हो सका। <button type="button" class="welcome-cta" style="margin-top:0.75rem;padding:0.45rem 1rem;" id="retry-lazy-load-btn">पुनः प्रयास करें</button>`;
      const retryBtn = document.getElementById('retry-lazy-load-btn');
      if (retryBtn) {
        retryBtn.onclick = () => {
          const loader = retryUid ? ensureWorkLoaded(poetId, retryUid) : ensurePoetDataLoaded(poetId);
          loader.then(() => {
            if (retryUid) loadWork(retryUid, false);
            else if (!sub) showPoetWelcome();
            else resolveWorkRoute(poetId, sub);
          }).catch(() => renderLazyLoadError(poetId, sub, retryUid));
        };
      }
    }
  }

  // Work Loading & Reading
  function loadWork(uid, updateHash = true) {
    const poetObj = state.poets[state.currentPoet];
    if (!poetObj) return;

    if (poetObj.chunkedByManifest && !poetObj.data[uid]) {
      const activePoetId = state.currentPoet;
      ensureWorkLoaded(activePoetId, uid)
        .then(() => {
          if (state.currentPoet === activePoetId) loadWork(uid, updateHash);
        })
        .catch(() => {
          if (state.currentPoet === activePoetId) renderLazyLoadError(activePoetId, '', uid);
        });
      return;
    }

    if (poetObj.lazyDataUrl && Object.keys(poetObj.data || {}).length === 0) {
      const activePoetId = state.currentPoet;
      ensurePoetDataLoaded(activePoetId)
        .then(() => {
          if (state.currentPoet === activePoetId) loadWork(uid, updateHash);
        })
        .catch(() => {
          if (state.currentPoet === activePoetId) renderLazyLoadError(activePoetId, '');
        });
      return;
    }

    const data = poetObj.data[uid];
    if (!data) return;

    state.currentUid = uid;

    // Update active highlight in sidebar
    el.kafiList.querySelectorAll('.kafi-item').forEach(item => {
      item.classList.toggle('active', item.dataset.uid === uid);
    });

    const activeItem = document.getElementById(`item-${uid}`);
    if (activeItem) {
      activeItem.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    // Populate poem view
    renderPoemReader(data);

    el.welcomeView.style.display = 'none';
    el.poemView.style.display = 'block';

    if (updateHash) {
      const g = data.genre;
      window.location.hash = `#/${state.currentPoet}/${g}-${data.id}`;
    }

    closeMobileSidebar();
    window.scrollTo({ top: 0, behavior: 'smooth' });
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
        return rendered.trim()
          ? `<div class="original-text-line">${rendered}</div>`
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
            <div class="verse-group-card sloka-line-gloss-card">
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
          <div class="verse-group-card">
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

    // Update Bookmark Button
    const isBookmarked = state.bookmarks.has(data.uid);
    el.bookmarkToggleBtn.textContent = isBookmarked ? '★' : '☆';
    el.bookmarkToggleBtn.style.color = isBookmarked ? 'var(--gold-primary)' : 'inherit';

    // Update Next/Prev buttons
    updateNavigationControls(data.uid);
    applyViewMode(state.viewMode || 'all');
  }

  function applyViewMode(mode) {
    state.viewMode = mode;
    hideWordPopover();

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
    }[mode] || { original: true, gloss: true, trans: true, commentary: true };

    Object.keys(sections).forEach(key => {
      if (sections[key]) {
        sections[key].style.display = visibility[key] ? 'block' : 'none';
      }
    });
  }

  function updateNavigationControls(currentUid) {
    const list = getFilteredManifest();
    const currIdx = list.findIndex(i => i.uid === currentUid);

    el.prevPoemBtn.disabled = currIdx <= 0;
    el.nextPoemBtn.disabled = currIdx < 0 || currIdx >= list.length - 1;

    el.prevPoemBtn.onclick = () => {
      if (currIdx > 0) {
        loadWork(list[currIdx - 1].uid, true);
      }
    };

    el.nextPoemBtn.onclick = () => {
      if (currIdx >= 0 && currIdx < list.length - 1) {
        loadWork(list[currIdx + 1].uid, true);
      }
    };

    el.returnHubBtn.onclick = () => {
      window.location.hash = '#/';
    };
  }

  // Global Cross-Poet Search (for Hub; folds Sindhi implosives)
  function handleGlobalSearch(query) {
    const q = foldSearchText(query.trim());
    if (!q) {
      el.hubSearchResults.style.display = 'none';
      el.hubSearchResults.innerHTML = '';
      return;
    }

    const allMatches = {};
    let totalMatches = 0;

    for (const [pId, pObj] of Object.entries(state.poets)) {
      const matches = (pObj.manifest || []).filter(i => {
        return foldSearchText(i.title || '').includes(q) ||
               foldSearchText(i.first_line || '').includes(q) ||
               foldSearchText(i.theme || '').includes(q);
      });
      if (matches.length > 0) {
        allMatches[pId] = matches;
        totalMatches += matches.length;
      }
    }

    if (totalMatches === 0) {
      el.hubSearchResults.innerHTML = `
        <div style="text-align: center; color: var(--text-faint); padding: 1.5rem;">
          '${escapeHTML(query)}' के लिए समस्त रचनाओं में कोई परिणाम नहीं मिला।
        </div>
      `;
      el.hubSearchResults.style.display = 'block';
      return;
    }

    let html = `<div style="margin-bottom: 0.75rem; font-weight: 600; font-size: 0.85rem; color: var(--text-muted);">${totalMatches} रचनाएं मिलीं:</div>`;

    for (const [pId, matches] of Object.entries(allMatches)) {
      const poet = state.poets[pId];
      html += `
        <div class="search-results-group">
          <h4 style="color: ${poet.color};">${poet.name} (${matches.length} परिणाम)</h4>
          ${matches.slice(0, 10).map(m => `
            <div class="search-result-item" onclick="window.location.hash='#/${pId}/${m.genre}-${m.id}'">
              <div>
                <div class="search-result-title">${escapeHTML(m.title)}</div>
                <div style="font-size: 0.78rem; color: var(--text-faint);">${escapeHTML(m.first_line || m.theme || '')}</div>
              </div>
              <span class="search-result-badge" style="border: 1px solid ${poet.color}; color: ${poet.color};">${m.genre_label || m.genre}</span>
            </div>
          `).join('')}
        </div>
      `;
    }

    el.hubSearchResults.innerHTML = html;
    el.hubSearchResults.style.display = 'block';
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

  function hideWordPopover() {
    if (el.wordPopover) el.wordPopover.hidden = true;
    if (state.activeWordEl) {
      state.activeWordEl.classList.remove('active-word');
      state.activeWordEl = null;
    }
  }

  function showWordPopover(anchorEl) {
    const ctx = state.currentPoemContext;
    if (!ctx || !el.wordPopover || !anchorEl) return;

    if (state.activeWordEl === anchorEl && !el.wordPopover.hidden) {
      hideWordPopover();
      return;
    }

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

  function openMobileSidebar() {
    if (window.innerWidth > 850) return;
    el.sidebar.classList.add('mobile-open');
    el.sidebarBackdrop.classList.add('active');
    document.body.classList.add('drawer-open');
    if (el.sidebarToggleBtn) el.sidebarToggleBtn.setAttribute('aria-expanded', 'true');
  }

  function closeMobileSidebar() {
    el.sidebar.classList.remove('mobile-open');
    el.sidebarBackdrop.classList.remove('active');
    document.body.classList.remove('drawer-open');
    if (el.sidebarToggleBtn) el.sidebarToggleBtn.setAttribute('aria-expanded', 'false');
  }

  function toggleBookmark(uid) {
    if (state.bookmarks.has(uid)) {
      state.bookmarks.delete(uid);
      showToast('पसंदीदा सूची से हटाया गया');
    } else {
      state.bookmarks.add(uid);
      showToast('★ पसंदीदा सूची में जोड़ा गया!');
    }
    localStorage.setItem('mystic_bookmarks', JSON.stringify(Array.from(state.bookmarks)));

    if (state.currentUid === uid) {
      const isBookmarked = state.bookmarks.has(uid);
      el.bookmarkToggleBtn.textContent = isBookmarked ? '★' : '☆';
      el.bookmarkToggleBtn.style.color = isBookmarked ? 'var(--gold-primary)' : 'inherit';
    }

    if (state.currentFilter === 'bookmarks') {
      renderSidebarList();
    }
  }

  // Event Listeners
  function attachEventListeners() {
    // Brand header click
    el.brandHeader.addEventListener('click', () => {
      window.location.hash = '#/';
    });

    // Nav Hub Button
    el.navHubBtn.addEventListener('click', () => {
      window.location.hash = '#/';
    });

    // Poet Switcher Button
    el.poetSwitcherBtn.addEventListener('click', () => {
      const poetList = ['bulleh-shah', 'sant-ravidas', 'sheikh-farid', 'meerabai', 'sant-kabir', 'saami'];
      const currIdx = poetList.indexOf(state.currentPoet);
      const nextPoetId = poetList[(currIdx + 1) % poetList.length];
      window.location.hash = `#/${nextPoetId}/`;
    });

    // Sidebar back to hub button
    el.sidebarBackToHub.addEventListener('click', () => {
      window.location.hash = '#/';
    });

    // Theme Toggle
    el.themeBtn.addEventListener('click', toggleTheme);

    // Sidebar Mobile Toggle
    el.sidebarToggleBtn.addEventListener('click', () => {
      if (el.sidebar.classList.contains('mobile-open')) {
        closeMobileSidebar();
      } else {
        openMobileSidebar();
      }
    });

    if (el.sidebarCloseBtn) {
      el.sidebarCloseBtn.addEventListener('click', closeMobileSidebar);
    }

    el.sidebarBackdrop.addEventListener('click', closeMobileSidebar);

    window.addEventListener('resize', () => {
      if (window.innerWidth > 850) closeMobileSidebar();
      hideWordPopover();
    });

    // Clickable words inside original text and gloss cards
    if (el.poemView) {
      el.poemView.addEventListener('click', (e) => {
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

    document.addEventListener('click', (e) => {
      if (!el.wordPopover || el.wordPopover.hidden) return;
      if (!el.wordPopover.contains(e.target) && !e.target.closest('.g-word')) {
        hideWordPopover();
      }
    });

    // Hub Search Input
    el.hubSearchInput.addEventListener('input', (e) => {
      handleGlobalSearch(e.target.value);
    });

    // Desktop Header Search
    el.searchInput.addEventListener('input', (e) => {
      const q = e.target.value;
      if (!state.currentPoet) {
        el.hubSearchInput.value = q;
        handleGlobalSearch(q);
      } else {
        state.searchQuery = q;
        renderSidebarList();
      }
    });

    // Sidebar Search
    el.sidebarSearchInput.addEventListener('input', (e) => {
      state.searchQuery = e.target.value;
      renderSidebarList();
    });

    // Keyboard shortcut / for search, Escape closes the popover or mobile drawer
    window.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        if (el.wordPopover && !el.wordPopover.hidden) {
          hideWordPopover();
          return;
        }
        if (el.sidebar.classList.contains('mobile-open')) {
          closeMobileSidebar();
        }
        return;
      }
      if (e.key === '/' && document.activeElement !== el.searchInput && document.activeElement !== el.hubSearchInput && document.activeElement !== el.sidebarSearchInput) {
        if (!state.currentPoet) {
          e.preventDefault();
          el.hubSearchInput.focus();
        } else if (window.innerWidth <= 850) {
          e.preventDefault();
          openMobileSidebar();
          setTimeout(() => el.sidebarSearchInput.focus({ preventScroll: true }), 120);
        } else {
          e.preventDefault();
          el.searchInput.focus();
        }
      }
    });

    // Back to top button
    if (el.backToTopBtn) {
      const updateBackToTop = () => {
        el.backToTopBtn.classList.toggle('show', window.scrollY > 600);
      };
      window.addEventListener('scroll', updateBackToTop, { passive: true });
      updateBackToTop();
      el.backToTopBtn.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      });
    }

    // Random Work Button
    el.randomBtn.addEventListener('click', () => {
      if (!state.currentPoet) {
        // Pick random poet across all 6 heritage masters
        const pIds = ['bulleh-shah', 'sant-ravidas', 'sheikh-farid', 'meerabai', 'sant-kabir', 'saami'];
        const chosenPoet = pIds[Math.floor(Math.random() * pIds.length)];
        const m = state.poets[chosenPoet].manifest;
        const randomItem = m[Math.floor(Math.random() * m.length)];
        window.location.hash = `#/${chosenPoet}/${randomItem.genre}-${randomItem.id}`;
      } else {
        const list = getFilteredManifest();
        if (list.length > 0) {
          const randomItem = list[Math.floor(Math.random() * list.length)];
          loadWork(randomItem.uid, true);
        }
      }
    });

    // Welcome Random Button
    const welcomeRand = document.getElementById('welcome-random-btn');
    if (welcomeRand) {
      welcomeRand.addEventListener('click', () => {
        el.randomBtn.click();
      });
    }

    // Bookmark Toggle Button
    el.bookmarkToggleBtn.addEventListener('click', () => {
      if (state.currentUid) {
        toggleBookmark(state.currentUid);
      }
    });

    // Bookmarks View Button
    el.bookmarksBtn.addEventListener('click', () => {
      if (!state.currentPoet) {
        window.location.hash = '#/bulleh-shah/';
      }
      state.currentFilter = 'bookmarks';
      const bTab = el.sidebarTabsContainer.querySelector('[data-filter="bookmarks"]');
      if (bTab) {
        el.sidebarTabsContainer.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        bTab.classList.add('active');
      }
      renderSidebarList();
    });

    // Copy Poem Button
    el.copyPoemBtn.addEventListener('click', () => {
      if (!state.currentUid) return;
      const poetObj = state.poets[state.currentPoet];
      const data = poetObj.data[state.currentUid];
      if (!data) return;

      const textToCopy = `【${data.title}】\nरचयिता: ${data.poet_name || 'महाकवि'}\n\n[मूल रचना]\n${(data.lines || []).join('\n')}\n\n[काव्यानुवाद]\n${data.hindi_translation || ''}\n\n[English Translation]\n${data.english_translation || ''}\n\nस्रोत: रहस्यवादी काव्य महाकोश (https://dg-code-source.github.io/mystic-poetry/)`;

      navigator.clipboard.writeText(textToCopy).then(() => {
        showToast('सम्पूर्ण रचना क्लिपबोर्ड पर कॉपी हो गई!');
      }).catch(() => {
        showToast('कॉपी करने में त्रुटि हुई');
      });
    });

    // Font Scaling
    el.fontIncBtn.addEventListener('click', () => {
      if (state.fontScale < 1.35) {
        state.fontScale += 0.08;
        document.documentElement.style.setProperty('--reader-font-scale', state.fontScale);
      }
    });

    el.fontDecBtn.addEventListener('click', () => {
      if (state.fontScale > 0.8) {
        state.fontScale -= 0.08;
        document.documentElement.style.setProperty('--reader-font-scale', state.fontScale);
      }
    });

    // View Mode Tabs (All / Verses / Gloss / Trans)
    el.viewModeTabs.forEach(tab => {
      tab.addEventListener('click', () => {
        el.viewModeTabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        applyViewMode(tab.dataset.mode);
      });
    });
  }

  // Public API for inline onclick handlers
  window.appAPI = {
    setGenreFilter: function (genreId) {
      state.currentFilter = genreId;
      const targetBtn = el.sidebarTabsContainer.querySelector(`[data-filter="${genreId}"]`);
      if (targetBtn) {
        el.sidebarTabsContainer.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        targetBtn.classList.add('active');
      }
      renderSidebarList();
      const list = getFilteredManifest();
      if (list.length > 0) {
        loadWork(list[0].uid, true);
      }
    }
  };

  // Start
  document.addEventListener('DOMContentLoaded', init);

})();
