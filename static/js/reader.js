/**
 * OCP Digital Critical Edition Reader Controller
 * Manages multi-pane parallel alignment, synchronized navigation, unit selection, and critical apparatus.
 */

const OCP_DOCUMENTS = [
  { filename: '1En.xml', title: '1 Enoch', lang: 'Ethiopic' },
  { filename: '2Bar.xml', title: '2 (Syriac Apocalypse of) Baruch', lang: 'Syriac' },
  { filename: '2Bar-Syr.xml', title: '2 Baruch (Syriac Text)', lang: 'Syriac' },
  { filename: '3Bar.xml', title: '3 (Greek Apocalypse of) Baruch', lang: 'Greek' },
  { filename: '3Macc.xml', title: '3 Maccabees', lang: 'Greek' },
  { filename: '4Bar.xml', title: '4 Baruch (Paraleipomena Ieremiou)', lang: 'Greek' },
  { filename: '4Ezra.xml', title: '4 Ezra (Syriac)', lang: 'Syriac' },
  { filename: '4Macc.xml', title: '4 Maccabees', lang: 'Greek' },
  { filename: '4Q548.xml', title: '4Q548 (Dead Sea Scrolls)', lang: 'Aramaic' },
  { filename: '5Ezra.xml', title: '5 Ezra (Latin)', lang: 'Latin' },
  { filename: '6Ezra.xml', title: '6 Ezra (Latin)', lang: 'Latin' },
  { filename: 'AdamEve.xml', title: 'Life of Adam and Eve', lang: 'Greek' },
  { filename: 'Amram.xml', title: 'Visions of Amram', lang: 'Aramaic' },
  { filename: 'AndronAsaph.xml', title: 'Andronicus and Asaph (Zodiac of the Patriarchs)', lang: 'Syriac' },
  { filename: 'ApDan.xml', title: 'Apocalypse of Daniel', lang: 'Greek' },
  { filename: 'ApEzra.xml', title: 'Greek Apocalypse of Ezra', lang: 'Greek' },
  { filename: 'ApocrEzek.xml', title: 'Apocryphon of Ezekiel', lang: 'Greek' },
  { filename: 'ArisEx.xml', title: 'Aristeas the Exegete', lang: 'Greek' },
  { filename: 'Aristob.xml', title: 'Aristobulus', lang: 'Greek' },
  { filename: 'Artap.xml', title: 'Artapanus', lang: 'Greek' },
  { filename: 'CithDavid.xml', title: 'Citharismus regis David contra daemonium Saulis', lang: 'Latin' },
  { filename: 'ClMal.xml', title: 'Cleodemus Malchus', lang: 'Greek' },
  { filename: 'ConfEsdr.xml', title: 'Confessio Esdrae (Oratio Esdrae)', lang: 'Latin' },
  { filename: 'DeAdam.xml', title: 'De Adami compositione et nomine', lang: 'Latin' },
  { filename: 'DeathJos.xml', title: 'Death of Joseph (Mors Joseph, CAVT 117)', lang: 'Ethiopic' },
  { filename: 'Demetr.xml', title: 'Demetrius the Chronographer', lang: 'Greek' },
  { filename: 'ElMod.xml', title: 'Eldad and Modad', lang: 'Greek' },
  { filename: 'Esdl.xml', title: 'Vision of Ezra (Latin)', lang: 'Latin' },
  { filename: 'Esdr.xml', title: '4 Ezra (Latin)', lang: 'Latin' },
  { filename: 'Eup.xml', title: 'Eupolemus', lang: 'Greek' },
  { filename: 'EzekTrag.xml', title: 'Ezekiel the Tragedian', lang: 'Greek' },
  { filename: 'HistRech.xml', title: 'History of the Rechabites', lang: 'Greek' },
  { filename: 'JosAsen.xml', title: 'Joseph and Aseneth', lang: 'Greek' },
  { filename: 'Jub.xml', title: 'Jubilees (Hebrew, Greek & Latin)', lang: 'Hebrew' },
  { filename: 'Jubi.xml', title: 'Jubilees (Latin Version)', lang: 'Latin' },
  { filename: 'Justus.xml', title: 'Justus of Tiberias', lang: 'Greek' },
  { filename: 'LAB.xml', title: 'Liber Antiquitatum Biblicarum (Pseudo-Philo, Latin)', lang: 'Latin' },
  { filename: 'LetAris.xml', title: 'Letter of Aristeas to Philocrates', lang: 'Greek' },
  { filename: 'LivPro.xml', title: 'Lives of the Prophets', lang: 'Greek' },
  { filename: 'Mois.xml', title: 'Assumption of Moses', lang: 'Latin' },
  { filename: 'NarrMois.xml', title: 'Narratio de Moyse et Josue', lang: 'Greek' },
  { filename: 'OrJos.xml', title: 'Prayer of Joseph', lang: 'Greek' },
  { filename: 'OrMan.xml', title: 'Prayer of Manasseh', lang: 'Greek' },
  { filename: 'OrMois.xml', title: 'Oratio Moysi in die obitus sui', lang: 'Latin' },
  { filename: 'PhEPoet.xml', title: 'Philo the Epic Poet', lang: 'Greek' },
  { filename: 'Ps-Eup.xml', title: 'Pseudo-Eupolemus', lang: 'Greek' },
  { filename: 'Ps151.xml', title: 'Psalm 151', lang: 'Hebrew' },
  { filename: 'PsHecat.xml', title: 'Pseudo-Hecataeus', lang: 'Greek' },
  { filename: 'PsOrph.xml', title: 'Pseudo-Orpheus (Testament)', lang: 'Greek' },
  { filename: 'PsPhoc.xml', title: 'Sentences of Pseudo-Phocylides', lang: 'Greek' },
  { filename: 'PsalmiSyr.xml', title: 'Syriac Apocryphal Psalms (Ps. 151–155)', lang: 'Syriac' },
  { filename: 'PssSol.xml', title: 'Psalms of Solomon', lang: 'Greek' },
  { filename: 'RevEsdr.xml', title: 'Revelatio Esdrae de qualitatibus anni', lang: 'Latin' },
  { filename: 'Sedrach.xml', title: 'Apocalypse of Sedrach', lang: 'Greek' },
  { filename: 'SibOr.xml', title: 'Sibylline Oracles', lang: 'Greek' },
  { filename: 'T12P.xml', title: 'Testaments of the Twelve Patriarchs', lang: 'Greek' },
  { filename: 'TAbA.xml', title: 'Testament of Abraham (Recension A)', lang: 'Greek' },
  { filename: 'TAbB.xml', title: 'Testament of Abraham (Recension B)', lang: 'Greek' },
  { filename: 'TAbr.xml', title: 'Testament of Abraham (Combined)', lang: 'Greek' },
  { filename: 'TAdam.xml', title: 'Testament of Adam', lang: 'Syriac' },
  { filename: 'THez.xml', title: 'Testament of Hezekiah (Ascension of Isaiah 3:13–4:18)', lang: 'English' },
  { filename: 'Thallus.xml', title: 'Thallus the Chronographer', lang: 'Greek' },
  { filename: 'Theod.xml', title: 'Theodotus', lang: 'Greek' },
  { filename: 'Theoph.xml', title: 'Theophilus', lang: 'Greek' },
  { filename: 'ThrenSeila.xml', title: 'Threnus Seilae filiae Iephte', lang: 'Latin' },
  { filename: 'TJob.xml', title: 'Testament of Job', lang: 'Greek' },
  { filename: 'TSol.xml', title: 'Testament of Solomon', lang: 'Greek' },
  { filename: 'TracSem.xml', title: 'Treatise of Shem', lang: 'Syriac' },
  { filename: 'VisEl.xml', title: 'Vision of Elijah (Latin)', lang: 'Latin' },
  { filename: 'Q_CAVT060.xml', title: 'Oratio Enosh (4Q369) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT064.xml', title: 'Dicta Michael (4Q529, 6Q23) (aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT065.xml', title: 'Oratio Michael (4Q471b) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT079.xml', title: 'Apocryphon Genesis (1Q20) (aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT082.xml', title: 'Apocalypsis Noe (1Q19, 1Q19bis, 4Q534, 4Q535, 4Q536) (hebraice et aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT083.xml', title: 'Admonitio de diluuio (4Q370) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT092.xml', title: 'Enarratio in patriarchis. (4Q464) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT094.xml', title: 'Apocryphon Melchisedech (11Q13) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT106.xml', title: 'Apocryphon Joseph (2Q22, 4Q371, 4Q372, 4Q373) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT120.xml', title: 'Testamentum Qahat (4Q542) (aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT122.xml', title: 'Apocryphon Moysi (1Q22, 1Q29, 4Q375, 4Q376) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT123.xml', title: 'Apocryphon Moysi (4Q377) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT124.xml', title: 'Apocryphon Moysi ? (2Q21) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT125.xml', title: 'Pseudo-Moyses (4Q385a, 4Q387a, 4Q388a, 4Q389, 4Q390) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT126.xml', title: 'De Hur et Miriam (4Q549) (aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT127.xml', title: 'Apocryphon Pentateuchi (4Q368) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT128.xml', title: 'Oratio de traditione exodi et occupationis (4Q374) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT145.xml', title: 'Psalmi Josue (4Q378, 4Q379) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT149.xml', title: 'Visio Samuel (4Q160) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT150.xml', title: 'Apocryphon de libris Regnorum (6Q9) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT151.xml', title: 'Apocryphon Dauid ? (2Q22) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT174.xml', title: 'Apocryphon Elisei (4Q481a) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT191.xml', title: 'Proto-Esther (4Q550) (aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT194.xml', title: 'Fragmenta Tobit (4Q196, 4Q197, 4Q198, 4Q199, 4Q200?, 4Q478?) (hebraice et aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT220.xml', title: 'Apocryphon Jeremiae A ? (4Q383) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT221.xml', title: 'Apocryphon Jeremiae B ? (4Q384) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT222.xml', title: 'Apocryphon Jeremiae C (4Q385b) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT240.xml', title: 'Lamentationes apocryphae (4Q179, 4Q501) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT242.xml', title: 'Pseudo-Ezechiel (4Q385, 4Q386, 4Q387, 4Q388, 4Q391?) (hebraice)', lang: 'Hebrew' },
  { filename: 'Q_CAVT243.xml', title: 'Noua Jerusalem (1Q32, 2Q24, 4Q232?, 4Q554, 4Q555, 5Q15, 11Q18) (hebraice et aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT248.xml', title: 'Apocryphon Danielis (4Q243, 4Q244, 4Q245) (aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT249.xml', title: 'Pseudo-Daniel (4Q246) (aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT250.xml', title: 'Apocryphon de quatuor regnis (4Q552, 4Q553) (aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT251.xml', title: 'Oratio Nabonid (4Q242) (aramaice)', lang: 'Aramaic' },
  { filename: 'Q_CAVT252.xml', title: 'Daniel et Susanna ? (4Q551) (aramaice)', lang: 'Aramaic' },
  { filename: 'VisKenaz.xml', title: 'Visio Kenaz (Visio Zenez)', lang: 'Latin' },
  { filename: 'HistCreatAdam.xml', title: "History of the Creation and Transgression of Adam (Armenian)", lang: 'English' },
  { filename: 'HistExpulAdam.xml', title: "History of the Expulsion of Adam from the Garden (Armenian)", lang: 'English' },
  { filename: 'WordsAdamSeth.xml', title: "Adam's Words unto Seth (Armenian)", lang: 'English' },
  { filename: 'DeathAdamArm.xml', title: "Death of Adam (Armenian)", lang: 'English' },
  { filename: 'EvEve.xml', title: "Gospel of Eve (Euangelium Euae)", lang: 'Greek' },
  { filename: 'HistMelch.xml', title: 'Historia de Melchisedech (Palaea historica)', lang: 'Greek' },
  { filename: 'VisDanUlt.xml', title: "Ultima visio Danielis (Last Vision of Daniel)", lang: 'Greek' },
  { filename: 'VisDanNov.xml', title: "Visio Danielis de tempore novissimo", lang: 'Greek' },
  { filename: 'SeferEliyahu.xml', title: "Sefer Eliyahu (Hebrew Apocalypse of Elijah)", lang: 'Hebrew' },
  { filename: 'ParaphrSeth.xml', title: "Paraphrasis Seth (Hippolytus, Refutatio V.19–22)", lang: 'Greek' },
  { filename: 'BaruchGnost.xml', title: "Baruch Gnosticus (Justin the Gnostic)", lang: 'Greek' },
  { filename: 'SibTib.xml', title: "Sibylla Tiburtina (Tiburtine Sibyl)", lang: 'Latin' },
  { filename: 'PsMeth.xml', title: "Apocalypse of Pseudo-Methodius (Latin)", lang: 'Latin' },
  { filename: 'LibMon.xml', title: "Liber Monas (Eighth Book of Moses)", lang: 'Greek' },
  { filename: 'HistJosGr.xml', title: "Historia Joseph (Greek fragments)", lang: 'Greek' },
  { filename: 'HistJosSyr.xml', title: "Historia Joseph (Syriac: the origin of Aseneth)", lang: 'Syriac' },
  { filename: 'ConflictAdam.xml', title: "Conflict of Adam and Eve with Satan", lang: 'English' },
  { filename: 'Ginza.xml', title: "Ginza (Liber Adami)", lang: 'German' },
  { filename: '5Macc.xml', title: "5 Maccabees", lang: 'English' },
  { filename: 'SermoDan.xml', title: "Sermo Johannis Chrysostomi e visionibus Danielis", lang: 'Greek' },
  { filename: 'Aphikia.xml', title: "The Story of Aphikia", lang: 'English' },
];

// Display labels for the database body fields exported to
// Alternate versions that share their parent text's introduction.
const INTRO_ALIASES = {
  '2Bar-Syr.xml': '2Bar.xml', 'Esdr.xml': '4Ezra.xml', 'Jubi.xml': 'Jub.xml',
  'TAbA.xml': 'TAbr.xml', 'TAbB.xml': 'TAbr.xml', 'ApDan_TEI.xml': 'ApDan.xml',
};

// static/docs/intros.json (mirrors DISPLAY_FIELDS in controllers/docs.py)
const INTRO_FIELD_TITLES = {
  introduction: 'Introduction',
  provenance: 'Provenance and Cultural Setting',
  themes: 'Major Themes',
  status: 'Current State of the OCP Text',
  manuscripts: 'Manuscripts',
  bibliography: 'Bibliography',
  corrections: 'Corrections',
  sigla: 'Sigla Used in the Text',
  copyright: 'Copyright Information'
};

class OcpReaderApp {
  constructor() {
    this.activeDoc = 'TJob.xml';
    this.currentFormat = 'grammateus';
    this.book = null;
    this.panes = [];
    this.nextPaneId = 1;
    this.currentFromRef = null;
    this.currentToRef = null;
    this.activePassage = null;
    this.currentFontSize = 18;

    this.initElements();
    this.initEvents();
    this.loadInitialState();
  }

  initElements() {
    this.docSelect = document.getElementById('docSelect');
    this.formatGrammBtn = document.getElementById('formatGrammBtn');
    this.formatTeiBtn = document.getElementById('formatTeiBtn');
    this.addPaneBtn = document.getElementById('addPaneBtn');
    this.themeToggle = document.getElementById('themeToggle');
    this.zoomInBtn = document.getElementById('zoomInBtn');
    this.zoomOutBtn = document.getElementById('zoomOutBtn');
    this.infoDrawerBtn = document.getElementById('infoDrawerBtn');
    this.closeDrawerBtn = document.getElementById('closeDrawerBtn');
    this.infoDrawerBackdrop = document.getElementById('infoDrawerBackdrop');
    
    this.fromRefSelect = document.getElementById('fromRefSelect');
    this.toRefSelect = document.getElementById('toRefSelect');
    this.prevBtn = document.getElementById('prevBtn');
    this.nextBtn = document.getElementById('nextBtn');
    this.activeRangeBadge = document.getElementById('activeRangeBadge');
    this.panesContainer = document.getElementById('panesContainer');
    this.msPopover = document.getElementById('msPopover');

    // Populate Document Switcher
    this.docSelect.innerHTML = OCP_DOCUMENTS.map(d => {
      return `<option value="${d.filename}">${d.title} (${d.lang})</option>`;
    }).join('');
  }

  initEvents() {
    // Document Switcher
    this.docSelect.addEventListener('change', (e) => {
      this.loadDocument(e.target.value);
    });

    // Format Switcher (Grammateus vs TEI P5)
    if (this.formatGrammBtn) {
      this.formatGrammBtn.addEventListener('click', () => this.setFormat('grammateus'));
    }
    if (this.formatTeiBtn) {
      this.formatTeiBtn.addEventListener('click', () => this.setFormat('tei'));
    }

    // Add Parallel Pane
    this.addPaneBtn.addEventListener('click', () => {
      this.addPane();
    });

    // Navigation Steppers
    this.prevBtn.addEventListener('click', () => this.navigateStep('prev'));
    this.nextBtn.addEventListener('click', () => this.navigateStep('next'));

    // Range Selectors
    this.fromRefSelect.addEventListener('change', (e) => {
      this.currentFromRef = e.target.value;
      this.refreshAllPanes();
    });
    this.toRefSelect.addEventListener('change', (e) => {
      this.currentToRef = e.target.value;
      this.refreshAllPanes();
    });

    // Text Zoom
    this.zoomInBtn.addEventListener('click', () => {
      this.currentFontSize = Math.min(32, this.currentFontSize + 1);
      this.updateFontSize();
    });
    this.zoomOutBtn.addEventListener('click', () => {
      this.currentFontSize = Math.max(12, this.currentFontSize - 1);
      this.updateFontSize();
    });

    // Info Drawer
    this.infoDrawerBtn.addEventListener('click', () => this.openInfoDrawer());
    this.closeDrawerBtn.addEventListener('click', () => this.closeInfoDrawer());
    this.infoDrawerBackdrop.addEventListener('click', (e) => {
      if (e.target === this.infoDrawerBackdrop) this.closeInfoDrawer();
    });

    // Theme Toggle
    this.themeToggle.addEventListener('click', () => {
      const current = document.documentElement.getAttribute('data-theme');
      const target = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', target);
      localStorage.setItem('ocp-theme', target);
    });

    // Close MS Popover on click outside
    document.addEventListener('click', (e) => {
      if (!e.target.closest('.ms-chip') && !e.target.closest('.ms-popover')) {
        this.msPopover.classList.remove('open');
      }
    });

    // Handle Browser PopState (Back/Forward)
    window.addEventListener('popstate', () => {
      this.loadInitialState();
    });
  }

  setFormat(format) {
    if (this.currentFormat === format) return;
    this.currentFormat = format;
    this.updateFormatButtons();
    this.updateUrlState();
    this.loadDocument(this.activeDoc, this.currentFromRef);
  }

  updateFormatButtons() {
    if (this.formatGrammBtn && this.formatTeiBtn) {
      if (this.currentFormat === 'tei') {
        this.formatTeiBtn.style.background = 'var(--accent-gold)';
        this.formatTeiBtn.style.color = '#fff';
        this.formatGrammBtn.style.background = 'transparent';
        this.formatGrammBtn.style.color = 'var(--text-muted)';
      } else {
        this.formatGrammBtn.style.background = 'var(--accent-gold)';
        this.formatGrammBtn.style.color = '#fff';
        this.formatTeiBtn.style.background = 'transparent';
        this.formatTeiBtn.style.color = 'var(--text-muted)';
      }
    }
  }

  loadInitialState() {
    const urlParams = new URLSearchParams(window.location.search);
    let doc = urlParams.get('doc') || 'TJob.xml';
    if (!doc.endsWith('.xml')) doc += '.xml';

    this.currentFormat = (urlParams.get('format') || '').toLowerCase() === 'tei' ? 'tei' : 'grammateus';
    this.updateFormatButtons();

    const match = OCP_DOCUMENTS.find(d => d.filename.toLowerCase() === doc.toLowerCase());
    if (match) {
      this.activeDoc = match.filename;
    } else if (/^[A-Za-z0-9._-]+\.xml$/.test(doc)) {
      this.activeDoc = doc;
      if (![...this.docSelect.options].some(o => o.value === doc)) {
        const opt = document.createElement('option');
        opt.value = doc;
        opt.textContent = doc.replace(/\.xml$/i, '');
        this.docSelect.appendChild(opt);
      }
    } else {
      this.activeDoc = 'TJob.xml';
    }

    this.docSelect.value = this.activeDoc;
    this.loadDocument(this.activeDoc, urlParams.get('ref'));
  }

  // Returns [from, to] if target is a reference in refs, or a range of two of them; else null.
  // References may themselves contain hyphens, so every hyphen is tried as the separator.
  resolveRefRange(target, refs) {
    if (refs.includes(target)) return [target, target];
    for (let i = target.indexOf('-'); i !== -1; i = target.indexOf('-', i + 1)) {
      const from = refs.indexOf(target.slice(0, i));
      const to = refs.indexOf(target.slice(i + 1));
      if (from !== -1 && to >= from) return [refs[from], refs[to]];
    }
    return null;
  }

  async loadDocument(filename, targetRef = null) {
    this.activeDoc = filename;
    this.docSelect.value = filename;
    this.panesContainer.innerHTML = '<div style="padding:40px; text-align:center; width:100%; color:var(--text-muted);">Loading electronic critical edition...</div>';

    try {
      const docPath = this.currentFormat === 'tei' ? `static/docs/tei/${filename}` : `static/docs/${filename}`;
      const res = await fetch(docPath);
      if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);
      const xmlText = await res.text();

      this.book = OcpTeiParser.parseBook(xmlText);

      // Find which version contains targetRef if targetRef is specified
      // (a single reference, or a "from-to" range as written by updateUrlState)
      let primaryVersionIdx = 0;
      let targetRange = null;
      if (targetRef) {
        for (let i = 0; i < this.book.versions.length && !targetRange; i++) {
          targetRange = this.resolveRefRange(targetRef, this.book.versions[i].references || []);
          if (targetRange) primaryVersionIdx = i;
        }
      }

      // Populate navigation dropdowns
      const primaryVersion = this.book.versions[primaryVersionIdx] || this.book.versions[0];
      const refs = (primaryVersion && primaryVersion.references) || [];

      this.fromRefSelect.innerHTML = refs.map(r => `<option value="${r}">${r}</option>`).join('');
      this.toRefSelect.innerHTML = refs.map(r => `<option value="${r}">${r}</option>`).join('');

      if (refs.length > 0) {
        if (targetRange) {
          [this.currentFromRef, this.currentToRef] = targetRange;
        } else {
          this.currentFromRef = refs[0];
          this.currentToRef = refs[Math.min(refs.length - 1, 4)];
        }
        this.fromRefSelect.value = this.currentFromRef;
        this.toRefSelect.value = this.currentToRef;
      }

      // Initialize Panes
      this.panes = [];
      this.nextPaneId = 1;

      // Add primary pane (critical edition / base version)
      this.panes.push({
        id: this.nextPaneId++,
        versionIdx: primaryVersionIdx,
        selectedMs: '__eclectic__',
        activeUnitId: null
      });

      // If document has an English translation or other parallel versions, automatically add second pane
      if (this.book.versions.length > 1) {
        const primaryFrag = primaryVersion ? primaryVersion.fragment : null;
        let englishIdx = this.book.versions.findIndex((v, idx) => 
          idx !== primaryVersionIdx &&
          (v.language || '').toLowerCase().includes('english') &&
          (!primaryFrag || v.fragment === primaryFrag)
        );
        if (englishIdx === -1) {
          englishIdx = this.book.versions.findIndex((v, idx) => 
            idx !== primaryVersionIdx && (v.language || '').toLowerCase().includes('english')
          );
        }
        const secondaryIdx = englishIdx !== -1 ? englishIdx : (primaryVersionIdx === 0 ? 1 : 0);
        this.panes.push({
          id: this.nextPaneId++,
          versionIdx: secondaryIdx,
          selectedMs: '__eclectic__',
          activeUnitId: null
        });
      }

      this.refreshAllPanes();
      this.updateUrlState();
      this.populateInfoDrawer();

    } catch (err) {
      console.error('Error loading document:', err);
      this.panesContainer.innerHTML = `
        <div style="padding:40px; text-align:center; width:100%; color:#ef4444;">
          <h3>Failed to load document (${filename})</h3>
          <p>${err.message}</p>
        </div>
      `;
    }
  }

  addPane(versionIdx = 0) {
    if (!this.book) return;
    const vIdx = Math.min(versionIdx, this.book.versions.length - 1);
    this.panes.push({
      id: this.nextPaneId++,
      versionIdx: vIdx,
      selectedMs: '__eclectic__',
      activeUnitId: null
    });
    this.refreshAllPanes();
  }

  removePane(paneId) {
    if (this.panes.length <= 1) return; // Keep at least one pane open
    this.panes = this.panes.filter(p => p.id !== paneId);
    this.refreshAllPanes();
  }

  navigateStep(direction) {
    if (!this.activePassage) return;
    if (direction === 'prev' && this.activePassage.hasPrev) {
      const step = (this.activePassage.endIndex - this.activePassage.startIndex + 1);
      const newStart = Math.max(0, this.activePassage.startIndex - step);
      const refs = this.book.versions[0].references;
      this.currentFromRef = refs[newStart];
      this.currentToRef = refs[newStart + step - 1] || refs[refs.length - 1];
    } else if (direction === 'next' && this.activePassage.hasNext) {
      const step = (this.activePassage.endIndex - this.activePassage.startIndex + 1);
      const newStart = this.activePassage.endIndex + 1;
      const refs = this.book.versions[0].references;
      this.currentFromRef = refs[newStart];
      this.currentToRef = refs[Math.min(refs.length - 1, newStart + step - 1)];
    }

    this.fromRefSelect.value = this.currentFromRef;
    this.toRefSelect.value = this.currentToRef;
    this.refreshAllPanes();
  }

  refreshAllPanes() {
    if (!this.book) return;

    const firstVersionIdx = this.panes[0] ? this.panes[0].versionIdx : 0;
    const firstVersion = this.book.versions[firstVersionIdx] || this.book.versions[0];
    const refs = (firstVersion && firstVersion.references) || [];

    // Ensure currentFromRef and currentToRef are valid for the active primary version
    if (refs.length > 0 && (!this.currentFromRef || !refs.includes(this.currentFromRef))) {
      this.currentFromRef = refs[0];
      this.currentToRef = refs[Math.min(refs.length - 1, 4)];
      this.fromRefSelect.innerHTML = refs.map(r => `<option value="${r}">${r}</option>`).join('');
      this.toRefSelect.innerHTML = refs.map(r => `<option value="${r}">${r}</option>`).join('');
      this.fromRefSelect.value = this.currentFromRef;
      this.toRefSelect.value = this.currentToRef;
    }

    this.panesContainer.innerHTML = '';
    this.activePassage = this.book.getPassage(firstVersionIdx, this.currentFromRef, this.currentToRef, '__eclectic__');

    this.activeRangeBadge.textContent = `${this.book.title} ${this.activePassage.refRange}`;
    this.prevBtn.disabled = !this.activePassage.hasPrev;
    this.nextBtn.disabled = !this.activePassage.hasNext;

    this.panes.forEach(pane => {
      const paneElem = this.createPaneElement(pane);
      this.panesContainer.appendChild(paneElem);
      this.renderPaneContent(pane, paneElem);
    });

    this.updateFontSize();
    this.updateUrlState();
  }

  createPaneElement(pane) {
    const version = this.book.versions[pane.versionIdx] || this.book.versions[0];
    const paneDiv = document.createElement('div');
    paneDiv.className = 'version-pane';
    paneDiv.id = `pane_${pane.id}`;

    const versionOptions = this.book.versions.map((v, idx) => {
      return `<option value="${idx}" ${idx === pane.versionIdx ? 'selected' : ''}>${v.title || 'Version ' + (idx + 1)} (${v.language || 'Original'})</option>`;
    }).join('');

    const availableMss = version.manuscripts || [];
    let msOptions = `<option value="__eclectic__">Base Text (Eclectic / Opt 0)</option>`;
    availableMss.forEach(m => {
      msOptions += `<option value="${m.abbrev}" ${pane.selectedMs === m.abbrev ? 'selected' : ''}>${m.abbrev} (${m.name || m.abbrev})</option>`;
    });

    paneDiv.innerHTML = `
      <div class="pane-header">
        <div class="pane-selectors">
          <select class="pane-select version-select" title="Switch Language Version">${versionOptions}</select>
          <select class="pane-select ms-select" title="Switch Base Manuscript">${msOptions}</select>
        </div>
        ${this.panes.length > 1 ? `<button class="pane-close-btn" title="Close column">&times;</button>` : ''}
      </div>
      <div class="pane-text-frame ${this.getScriptClass(version.language)}"></div>
      <div class="pane-apparatus-frame">
        <div class="apparatus-header">
          <span class="apparatus-title">Critical Apparatus</span>
          <span class="apparatus-unit-badge">Click any text unit</span>
        </div>
        <div class="apparatus-content">
          <p style="color:var(--text-muted); font-style:italic;">Select a word or unit above to inspect manuscript variants and readings.</p>
        </div>
      </div>
    `;

    // Pane Events
    const vSelect = paneDiv.querySelector('.version-select');
    vSelect.addEventListener('change', (e) => {
      pane.versionIdx = parseInt(e.target.value, 10);
      pane.selectedMs = '__eclectic__';
      this.refreshAllPanes();
    });

    const mSelect = paneDiv.querySelector('.ms-select');
    mSelect.addEventListener('change', (e) => {
      pane.selectedMs = e.target.value;
      this.renderPaneContent(pane, paneDiv);
    });

    const closeBtn = paneDiv.querySelector('.pane-close-btn');
    if (closeBtn) {
      closeBtn.addEventListener('click', () => {
        this.removePane(pane.id);
      });
    }

    return paneDiv;
  }

  getScriptClass(language) {
    const l = (language || '').toLowerCase();
    if (l.includes('english')) return 'script-english';
    if (l.includes('greek')) return 'script-greek';
    if (l.includes('syriac')) return 'script-syriac';
    if (l.includes('ethiopic')) return 'script-ethiopic';
    if (l.includes('latin')) return 'script-latin';
    if (l.includes('aramaic') || l.includes('hebrew')) return 'script-aramaic';
    return 'script-english';
  }

  renderPaneContent(pane, paneElem) {
    const textFrame = paneElem.querySelector('.pane-text-frame');
    const apparatusContent = paneElem.querySelector('.apparatus-content');
    const apparatusUnitBadge = paneElem.querySelector('.apparatus-unit-badge');

    const passage = this.book.getPassage(pane.versionIdx, this.currentFromRef, this.currentToRef, pane.selectedMs);

    let html = '';
    let firstUnitWithVariants = null;

    passage.sections.forEach(sec => {
      html += `<div class="section-ref-heading">${sec.ref}</div> `;
      sec.units.forEach(u => {
        if (!firstUnitWithVariants && u.hasVariants) {
          firstUnitWithVariants = u.id;
        }
        const isActive = pane.activeUnitId === u.id;
        const classes = [
          'ocp-unit',
          u.hasVariants ? 'has-variants' : '',
          isActive ? 'active' : '',
          u.isOmitted ? 'is-omitted' : '',
          u.indent ? 'is-indented' : ''
        ].filter(Boolean).join(' ');

        if (u.linebreak === 'before' || u.linebreak === 'both') {
          html += `<br/>`;
        }
        const displayText = u.isOmitted ? '\u2E06' : u.readingText;
        html += `<span class="${classes}" data-unit="${u.id}" data-ref="${u.ref}">${displayText}</span> `;
        if (u.linebreak === 'doubleFollowing') {
          html += `<br/><br/>`;
        } else if (u.linebreak === 'following' || u.linebreak === 'both' || u.linebreak === true || u.linebreak === 'yes') {
          html += `<br/>`;
        }
      });
      html += `<br/>`;
    });

    textFrame.innerHTML = html;

    // Attach click events on units
    textFrame.querySelectorAll('.ocp-unit').forEach(unitSpan => {
      unitSpan.addEventListener('click', () => {
        const uId = unitSpan.getAttribute('data-unit');
        pane.activeUnitId = uId;
        textFrame.querySelectorAll('.ocp-unit').forEach(s => s.classList.remove('active'));
        unitSpan.classList.add('active');
        this.renderPaneApparatus(pane, paneElem, uId);
      });
    });

    // Default active unit
    const activeId = pane.activeUnitId || firstUnitWithVariants;
    if (activeId) {
      pane.activeUnitId = activeId;
      const targetSpan = textFrame.querySelector(`[data-unit="${activeId}"]`);
      if (targetSpan) targetSpan.classList.add('active');
      this.renderPaneApparatus(pane, paneElem, activeId);
    }
  }

  renderPaneApparatus(pane, paneElem, unitId) {
    const apparatusContent = paneElem.querySelector('.apparatus-content');
    const apparatusUnitBadge = paneElem.querySelector('.apparatus-unit-badge');
    const version = this.book.versions[pane.versionIdx];

    const appData = this.book.getApparatus(pane.versionIdx, unitId);
    if (!appData) return;

    apparatusUnitBadge.textContent = `Ref: ${appData.ref} (Unit ${appData.unitId})`;

    let tableHtml = `
      <table class="apparatus-table">
        <thead>
          <tr>
            <th class="col-mss">Witnesses</th>
            <th>Reading</th>
          </tr>
        </thead>
        <tbody>
    `;

    appData.readings.forEach(r => {
      const mssChips = r.mss.map(m => `<span class="ms-chip" data-ms="${m}">${m}</span>`).join(' ');
      const isBaseOption = r.option === '0' || r.option === 0;
      const readingText = r.isOmission ? '<span style="color:var(--text-muted); font-style:italic;">\u2E06</span>' : r.text;

      tableHtml += `
        <tr>
          <td class="col-mss">
            ${mssChips || '<span style="color:var(--text-muted); font-style:italic;">(all other mss)</span>'}
            ${isBaseOption ? ' <small style="color:var(--accent-gold-dark); font-weight:700;">[Base]</small>' : ''}
          </td>
          <td class="reading-text-cell ${this.getScriptClass(version.language)}">
            ${readingText}
          </td>
        </tr>
      `;
    });

    tableHtml += `</tbody></table>`;

    if (appData.omittedMss && appData.omittedMss.length > 0) {
      const omittedChips = appData.omittedMss.map(m => `<span class="ms-chip" data-ms="${m}">${m}</span>`).join(' ');
      tableHtml += `
        <div class="omission-notice">
          <strong>Not attested in:</strong> ${omittedChips}
        </div>
      `;
    }

    apparatusContent.innerHTML = tableHtml;

    // Attach MS Chip Click / Tooltip
    apparatusContent.querySelectorAll('.ms-chip').forEach(chip => {
      chip.addEventListener('click', (e) => {
        const msAbbrev = chip.getAttribute('data-ms');
        const meta = appData.manuscriptMeta[msAbbrev] || this.book.getManuscriptMetadata(msAbbrev);
        this.showMsPopover(chip, meta);
        e.stopPropagation();
      });
    });
  }

  showMsPopover(targetElem, meta) {
    if (!meta) return;

    this.msPopover.innerHTML = `
      <h5>${meta.name || meta.abbrev} (${meta.abbrev})</h5>
      <div class="ms-popover-meta">Language: ${meta.language || 'N/A'} | Status: ${meta.show === 'no' ? 'Apparatus only' : 'Full witness'}</div>
      ${meta.bibliography ? `<div class="ms-popover-bib"><strong>Bibliography:</strong> ${meta.bibliography}</div>` : ''}
    `;

    const rect = targetElem.getBoundingClientRect();
    this.msPopover.style.top = `${rect.bottom + window.scrollY + 6}px`;
    this.msPopover.style.left = `${Math.min(window.innerWidth - 340, rect.left + window.scrollX)}px`;
    this.msPopover.classList.add('open');
  }

  updateFontSize() {
    document.querySelectorAll('.pane-text-frame').forEach(f => {
      f.style.fontSize = `${this.currentFontSize}px`;
    });
  }

  updateUrlState() {
    const url = new URL(window.location);
    url.searchParams.set('doc', this.activeDoc);
    if (this.currentFromRef) url.searchParams.set('ref', `${this.currentFromRef}-${this.currentToRef}`);
    if (this.currentFormat === 'tei') {
      url.searchParams.set('format', 'tei');
    } else {
      url.searchParams.delete('format');
    }
    window.history.replaceState({}, '', url);
  }

  openInfoDrawer() {
    this.infoDrawerBackdrop.classList.add('open');
  }

  closeInfoDrawer() {
    this.infoDrawerBackdrop.classList.remove('open');
  }

  // Fetch the document introductions exported from the SQLite db
  // (scripts/export_intros.py -> static/docs/intros.json). Fetched at most
  // once per page load; results are shared across documents.
  async loadIntros() {
    if (!this.introsPromise) {
      this.introsPromise = fetch('static/docs/intros.json')
        .then(res => res.ok ? res.json() : Promise.reject(new Error(`HTTP ${res.status}`)))
        .catch(err => {
          console.warn('Could not load document introductions:', err);
          this.introsPromise = null; // allow retry on next drawer open
          return null;
        });
    }
    return this.introsPromise;
  }

  async loadZoteroLinks() {
    if (!this.zoteroPromise) {
      this.zoteroPromise = Promise.all([
        fetch('static/data/catalog.json').then(r => r.ok ? r.json() : []).catch(() => []),
        fetch('static/data/zotero_links.json').then(r => r.ok ? r.json() : {}).catch(() => ({}))
      ]).then(([catalog, zotero]) => ({ catalog, zotero }))
        .catch(() => {
          this.zoteroPromise = null;
          return { catalog: [], zotero: {} };
        });
    }
    return this.zoteroPromise;
  }

  zoteroSectionHtml() {
    const entry = this.zoteroData;
    if (!entry) return '';
    const esc = (s) => String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    const items = (entry.public_items || []).slice(0, 10);
    const listHtml = items.length > 0
      ? `<ul style="padding-left:18px; margin-top:8px; font-size:0.88rem; color:var(--text-muted);">
          ${items.map(it => `<li><a href="${esc(it.url)}" target="_blank" rel="noopener">${esc(it.citation)}</a> <a href="${esc(it.zotero_url)}" target="_blank" rel="noopener" style="font-size:0.82em; opacity:0.8;">[Zotero]</a></li>`).join('')}
        </ul>`
      : '';
    return `
      <div class="drawer-section">
        <h4>Bibliography (Zotero)</h4>
        <p><a href="${esc(entry.collection_url)}" target="_blank" rel="noopener" class="btn-header" style="display:inline-flex;">Browse ${entry.item_count} items in Zotero &nearr;</a></p>
        ${listHtml}
      </div>`;
  }

  async populateInfoDrawer() {
    if (!this.book) return;
    const drawerTitle = document.getElementById('drawerDocTitle');
    const drawerBody = document.getElementById('drawerDocBody');
    const requestedDoc = this.activeDoc;
    this.zoteroData = null;

    // Render everything except the intro immediately, then stream the
    // introduction/body fields in when the JSON arrives.
    drawerTitle.textContent = this.book.title;

    let mssListHtml = '';
    const allMss = this.book.manuscripts || [];
    if (allMss.length > 0) {
      mssListHtml = `
        <div class="drawer-section">
          <h4>Manuscript Witnesses (${allMss.length})</h4>
          <ul style="padding-left:18px; font-size:0.9rem; color:var(--text-muted);">
            ${allMss.map(m => `<li><strong>${m.abbrev}</strong>: ${m.name || m.abbrev} ${m.bibliography ? ' &mdash; <em>' + m.bibliography + '</em>' : ''}</li>`).join('')}
          </ul>
        </div>
      `;
    }

    const drawerHtml = () => {
      const introSections = this.introSectionsHtml();
      return `${introSections}
      <div class="drawer-section">
        <h4>Document Information</h4>
        <p><strong>Title:</strong> ${this.book.title}</p>
        <p><strong>Filename:</strong> <code>${this.activeDoc}</code></p>
        <p><strong>Active Format:</strong> <code>${this.currentFormat === 'tei' ? 'TEI P5 (Parallel Segmentation)' : 'Grammateus DTD'}</code></p>
        <p><strong>Text Structure:</strong> ${this.book.textStructure}</p>
        <p><strong>Versions:</strong> ${this.book.versions.map(v => v.title + ' (' + v.language + ')').join(', ')}</p>
      </div>
      ${mssListHtml}
      ${this.zoteroSectionHtml()}
      <div class="drawer-section">
        <h4>How to Cite This Edition</h4>
        <div style="background:var(--bg-panel-secondary); padding:12px; border-radius:6px; font-family:var(--font-body); font-size:0.95rem;">
          ${this.citationHtml()}
        </div>
      </div>
      <div class="drawer-section">
        <h4>XML Source Files</h4>
        <div style="display:flex; gap:10px; flex-wrap:wrap; margin-top:8px;">
          <a href="static/docs/tei/${this.activeDoc}" target="_blank" class="btn-header ${this.currentFormat === 'tei' ? 'btn-primary-header' : ''}" style="display:inline-flex;">View TEI P5 XML</a>
          <a href="static/docs/${this.activeDoc}" target="_blank" class="btn-header ${this.currentFormat !== 'tei' ? 'btn-primary-header' : ''}" style="display:inline-flex;">View Grammateus XML</a>
        </div>
      </div>`;
    };

    drawerBody.innerHTML = drawerHtml();

    const [intros, zdata] = await Promise.all([this.loadIntros(), this.loadZoteroLinks()]);
    if (this.activeDoc !== requestedDoc) return;
    // Re-render only if the user hasn't switched documents while we waited.
    const introKey = intros && (intros.documents[this.activeDoc] ? this.activeDoc : INTRO_ALIASES[this.activeDoc]);
    if (introKey && intros.documents[introKey]) {
      this.introData = Object.assign({_docKey: this.activeDoc}, intros.documents[introKey]);
    } else if (!intros) {
      this.introData = null;
    }
    const catMatch = (zdata.catalog || []).find(e => e.filename === this.activeDoc);
    this.zoteroData = (catMatch && zdata.zotero && zdata.zotero[catMatch.id]) || null;
    drawerBody.innerHTML = drawerHtml();
  }

  // Per-document "how to cite" text (with that document's own editors),
  // exported from the docs.citation_format column. Falls back to the
  // generic site-wide OCP citation for the handful of documents that have
  // no citation_format on record, or before intros.json has loaded.
  citationHtml() {
    const entry = this.introData && this.activeDoc === this.introData._docKey
      ? this.introData
      : null;
    if (entry && entry.citation) return entry.citation;
    return `Ian W. Scott and Ken M. Penner, eds. <em>The Online Critical Pseudepigrapha: ${this.book.title}</em>. Atlanta: Society of Biblical Literature / Online: pseudepigrapha.org.`;
  }

  // Build the introduction / provenance / themes ... HTML from data exported
  // out of the database by scripts/export_intros.py.
  introSectionsHtml() {
    const entry = this.introData && this.activeDoc === this.introData._docKey
      ? this.introData
      : null;
    if (!entry) {
      return `
      <div class="drawer-section">
        <h4>Introduction</h4>
        <p style="color:var(--text-muted); font-size:0.9rem;">Introduction text is not yet available for offline reading.</p>
      </div>`;
    }
    const sections = Object.entries(entry.fields || {}).map(([key, html]) => `
      <div class="drawer-section intro-body-field" id="intro-${key}">
        <h4>${INTRO_FIELD_TITLES[key] || key}</h4>
        <div class="intro-body-content">${html}</div>
      </div>`).join('');
    return sections;
  }
}

// Initialize on DOM ready
document.addEventListener('DOMContentLoaded', () => {
  window.ocpReader = new OcpReaderApp();
});
