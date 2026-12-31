const PAYHIP_BASE = "https://payhip.com";
const FREE_KIT_PATH = "/b/6PhNH";
const STORE_PATH = "/LoopFrame";

function buildPayhipUrl(path, campaign) {
  const params = new URLSearchParams({
    utm_source: "loopframe_site",
    utm_medium: "referral",
    utm_campaign: campaign || "catalog"
  });
  return `${PAYHIP_BASE}${path}?${params.toString()}`;
}

const CATEGORIES = [
  { id: "all", en: "All Kits", he: "כל הערכות" },
  { id: "cozy", en: "Cozy, Talk & Study", he: "שיחה, לימודים ואווירה" },
  { id: "games", en: "Games & Action", he: "גיימינג ואקשן" },
  { id: "characters", en: "Animated Characters", he: "דמויות מונפשות" },
  { id: "kids", en: "Kids & Family", he: "ילדים ומשפחה" },
  { id: "shops", en: "Shops & Creators", he: "חנויות ויוצרים" }
];

const KITS = [
  {
    id: "blossom-garden",
    name: "Blossom Garden",
    price: "$9.90",
    category: "cozy",
    path: "/b/hyEe2",
    gradient: "linear-gradient(135deg, #9D4EDD 0%, #EC4899 55%, #F59E0B 100%)",
    en: "Pink trees over a quiet pond, made for gentle creative streams.",
    he: "עצי פריחה ורודים מעל אגם שקט — מושלם ללייבים רגועים ויצירה."
  },
  {
    id: "rainy-cafe",
    name: "Rainy Cafe",
    price: "$9.90",
    category: "cozy",
    path: "/b/j4GYn",
    gradient: "linear-gradient(135deg, #1E293B 0%, #7C2D12 55%, #D97706 100%)",
    en: "Warm lamps and rain on the window, made for long and cozy talks.",
    he: "מנורות חמימות וגשם על החלון — לשיחות ערב, קפה ולימודים בלייב."
  },
  {
    id: "robo-buddy",
    name: "Robo Buddy (Mascot)",
    price: "$12.90",
    category: "characters",
    path: "/b/xikDj",
    gradient: "linear-gradient(135deg, #0F766E 0%, #0D9488 55%, #F59E0B 100%)",
    en: "Animated friendly robot mascot kit with vertical screens, frame & 3 alerts.",
    he: "ערכת דמות רובוט מונפשת עם מסכי המתנה, מסגרת למצלמה ו-3 התראות."
  },
  {
    id: "space-pal",
    name: "Space Pal (Mascot)",
    price: "$12.90",
    category: "characters",
    path: "/b/mvC0c",
    gradient: "linear-gradient(135deg, #0F172A 0%, #1D4ED8 60%, #06B6D4 100%)",
    en: "Charming animated space mascot kit built for interactive vertical lives.",
    he: "דמות חלל מונפשת ללייבים אינטראקטיביים בטיקטוק ויוטיוב שורטס."
  },
  {
    id: "inventor-workshop",
    name: "Inventor Workshop",
    price: "$9.90",
    category: "shops",
    path: "/b/inZrx",
    gradient: "linear-gradient(135deg, #292524 0%, #92400E 58%, #D97706 100%)",
    en: "Brass wheels, plans and glowing glass tubes for makers, coding and building lives.",
    he: "גלגלי שיניים, שרטוטים ותאורה חמה — ליוצרים, מייקרים וקידוד בלייב."
  },
  {
    id: "flower-shop",
    name: "Flower Shop",
    price: "$9.90",
    category: "shops",
    path: "/b/d6PeA",
    gradient: "linear-gradient(135deg, #166534 0%, #15803D 50%, #F59E0B 100%)",
    en: "Fresh bouquets and morning light, made for shops, gifts and craft lives.",
    he: "זרי פרחים ואור בוקר טבעי — אידאלי ללייבים של חנויות, מתנות ויצירה."
  },
  {
    id: "jewel-showroom",
    name: "Jewel Showroom",
    price: "$9.90",
    category: "shops",
    path: "/b/6Is7o",
    gradient: "linear-gradient(135deg, #0F172A 0%, #0F766E 55%, #EAB308 100%)",
    en: "Elegant showcase ambiance built for jewelry, fashion and live shopping streams.",
    he: "אווירת אולם תצוגה יוקרתית למכירות בלייב של תכשיטים, אופנה ומתנות."
  },
  {
    id: "toy-room",
    name: "Toy Room",
    price: "$9.90",
    category: "kids",
    path: "/b/IjNha",
    gradient: "linear-gradient(135deg, #0284C7 0%, #F59E0B 55%, #EF4444 100%)",
    en: "Wooden blocks, a little train and balloons, made for kids and family lives.",
    he: "קוביות עץ, רכבת קטנה ובלונים — מותאם ללייבים לילדים ומשפחה."
  },
  {
    id: "sunny-farm",
    name: "Sunny Farm",
    price: "$9.90",
    category: "kids",
    path: "/b/TCR45",
    gradient: "linear-gradient(135deg, #15803D 0%, #65A30D 55%, #DC2626 100%)",
    en: "A red barn, neat fields and baskets of vegetables for farm and family games.",
    he: "אסם אדום ושדות ירוקים — למשחקי חווה ולייבים משפחתיים שמחים."
  },
  {
    id: "castle-gate",
    name: "Castle Gate",
    price: "$9.90",
    category: "games",
    path: "/b/IfDLx",
    gradient: "linear-gradient(135deg, #1E293B 0%, #475569 50%, #EA580C 100%)",
    en: "High towers and burning torches, made for kingdom and strategy games.",
    he: "מגדלים גבוהים ולפידים בוערים — למשחקי אסטרטגיה, פנטזיה וגיימינג."
  },
  {
    id: "quiet-harbor",
    name: "Quiet Harbor",
    price: "$9.90",
    category: "games",
    path: "/b/2nOez",
    gradient: "linear-gradient(135deg, #0C4A6E 0%, #0369A1 52%, #F97316 100%)",
    en: "Small boats and lanterns at sunset, made for fishing games and calm evenings.",
    he: "סירות קטנות ופנסים בשקיעה — למשחקי דיג, הרפתקאות וערבים רגועים."
  },
  {
    id: "sky-islands",
    name: "Sky Islands",
    price: "$9.90",
    category: "games",
    path: "/b/ghuoK",
    gradient: "linear-gradient(135deg, #0284C7 0%, #0D9488 55%, #F59E0B 100%)",
    en: "Floating islands in bright skies, crafted for adventure and sandbox gaming.",
    he: "איים מרחפים בשמיים פתוחים — למשחקי הרפתקאות ו-Sandbox."
  },
  {
    id: "night-train",
    name: "Night Train",
    price: "$9.90",
    category: "cozy",
    path: "/b/jTrc2",
    gradient: "linear-gradient(135deg, #0F172A 0%, #1E3A8A 58%, #F59E0B 100%)",
    en: "Atmospheric night cabin passing glowing lights — ideal for late-night chats.",
    he: "קרון רכבת לילי ואורות נוף חולפים — אווירה מושלמת ללייבים ליליים."
  },
  {
    id: "desert-night",
    name: "Desert Night",
    price: "$9.90",
    category: "cozy",
    path: "/b/JUFf3",
    gradient: "linear-gradient(135deg, #1E1B4B 0%, #7C2D12 58%, #F59E0B 100%)",
    en: "Starlit dunes and warm camp lanterns for storytelling and relaxed vertical streams.",
    he: "לילה מדברי זרוע כוכבים ופנסים חמים — לשיחות, מוזיקה וסיפורים."
  },
  {
    id: "snow-cabin",
    name: "Snow Cabin",
    price: "$9.90",
    category: "cozy",
    path: "/b/HFpxZ",
    gradient: "linear-gradient(135deg, #0F172A 0%, #0369A1 55%, #EA580C 100%)",
    en: "Warm fireplace cabin framed by falling snow for winter study and chat streams.",
    he: "בקתת עץ חמימה מול שלג יורד — ללייבים רגועים של שיחה ולימודים."
  },
  {
    id: "glass-greenhouse",
    name: "Glass Greenhouse",
    price: "$9.90",
    category: "shops",
    path: "/b/4jVJW",
    gradient: "linear-gradient(135deg, #064E3B 0%, #0D9488 55%, #84CC16 100%)",
    en: "Sunlit botanical conservatory tailored for plant creators, crafts and cozy talks.",
    he: "חממת זכוכית שטופת שמש ליוצרי תוכן, צמחים, עבודות יד ולייבים רגועים."
  }
];

const COPY = {
  en: {
    navCatalog: "Kits",
    navCompare: "Before & After",
    navSetup: "Setup",
    navFaq: "FAQ",
    headerCta: "Get Free Kit",
    eyebrow: "Vertical 9:16 • English & Hebrew Included",
    heroTitle: "Animated overlays that make your vertical live stream look like a studio",
    heroLead:
      "Moving waiting screens, a clean camera frame, and 3 sound alerts built specifically for 1080×1920 vertical streams — ready in both English and Hebrew for TikTok LIVE, YouTube Shorts, and OBS.",
    ctaFree: "Download Free Starter Kit",
    ctaBrowse: "Browse 16+ Overlay Kits",
    spec1Title: "1080×1920 Vertical",
    spec1Sub: "Built natively for mobile lives",
    spec2Title: "English & Hebrew",
    spec2Sub: "Both languages included in every kit",
    spec3Title: "2-Minute Setup",
    spec3Sub: "Works in TikTok LIVE Studio & OBS",
    simAlertLabel: "New Follower!",
    simAlertUser: "@maya_streams joined",
    simScreenTitle: "Starting Soon",
    simScreenSub: "Settle in and say hi in chat",
    simFooter: "1080×1920 • Animated + Sound Alerts",
    simBtnAlert: "Preview Alert",
    simBtnScene: "Switch Scene",
    compatLabel: "Works seamlessly with:",
    compareTitle: "Turn a plain camera feed into a memorable live channel",
    compareDesc:
      "Viewers scrolling TikTok LIVE or YouTube Shorts decide in under two seconds whether to stop. A cohesive animated screen, framed camera, and crisp sound alert instantly signal a pro stream.",
    comparePt1: "Animated Starting Soon & waiting loops that keep viewers engaged before you appear.",
    comparePt2: "Clean vertical webcam frame designed so chat overlays never cover your face.",
    comparePt3: "3 matching alerts with sound (Follower, Gift/Sub, Thank You) in English & Hebrew.",
    comparePt4: "Family-friendly art direction reviewed by hand — no cluttered neon templates.",
    compareCta: "Try the Free Kit First",
    stylesTitle: "Five distinct moods across 16+ ready-to-stream kits",
    stylesDesc:
      "Whether you host cozy study sessions, strategy gaming, family shows, or live product sales — pick the world that matches your channel.",
    catalogTitle: "Explore Loop & Frame Kits",
    catalogDesc:
      "Every kit includes 1080×1920 animated screens, camera frame, and 3 sound alerts in English & Hebrew. Instant digital download via Payhip.",
    kitSpecLine: "Vertical 1080×1920 • Animated screens • Live frame • 3 alerts",
    kitBuyBtn: "View on Payhip",
    freeBannerTitle: "Not sure which kit fits? Start with the Free Kit.",
    freeBannerDesc:
      "Test Loop & Frame on your own TikTok LIVE Studio or OBS setup in two minutes — zero risk, full vertical 9:16 quality, in English and Hebrew.",
    freeBannerCta: "Get the Free Kit ($0)",
    freeBannerStore: "Visit Full Payhip Store",
    stepsTitle: "Go live with a new look in 3 simple steps",
    stepsDesc: "No After Effects, no editing software, and no plugins required.",
    step1Title: "1. Download your kit",
    step1Desc: "Pick the Free Kit or any $9.90 / $12.90 kit on Payhip and unzip the English or Hebrew folder.",
    step2Title: "2. Drop into OBS or TikTok LIVE Studio",
    step2Desc: "Add the animated waiting loop as a Media Source and layer the transparent camera frame over your webcam.",
    step3Title: "3. Connect the 3 sound alerts & go live",
    step3Desc: "Upload the included alerts to Streamlabs, StreamElements, or TikTok LIVE Studio and start streaming.",
    faqTitle: "Frequently Asked Questions",
    faq1Q: "Are both English and Hebrew really included in every kit?",
    faq1A: "Yes! Every Loop & Frame kit includes dedicated text and alert variations in both English and Hebrew (RTL-ready), so you can switch languages anytime without buying twice.",
    faq2Q: "Which streaming apps do Loop & Frame kits work with?",
    faq2A: "All files are standard 1080×1920 vertical video loops, transparent PNG frames, and audio/visual alerts compatible with TikTok LIVE Studio, OBS Studio, Streamlabs Desktop, and Prism Live Studio.",
    faq3Q: "Are the kits suitable for family and business live streams?",
    faq3A: "Yes. Every kit is created with a warm, family-friendly visual style and reviewed by hand before release — ideal for kids/family channels, makers, shops, cozy chats, and gamers.",
    faq4Q: "Can I test a kit before buying?",
    faq4A: "Absolutely — grab our Free Starter Kit from the Payhip store to test setup, layout, and quality directly in your streaming app.",
    footerNote: "Independent vertical stream design studio • Digital downloads powered by Payhip."
  },
  he: {
    navCatalog: "ערכות",
    navCompare: "לפני ואחרי",
    navSetup: "התקנה",
    navFaq: "שאלות נפוצות",
    headerCta: "ערכה חינמית",
    eyebrow: "אנכי 9:16 • כולל עברית ואנגלית בכל ערכה",
    heroTitle: "עיצוב מונפש שהופך את הלייב האנכי שלך לאולפן מקצועי",
    heroLead:
      "מסכי המתנה בתנועה, מסגרת מעוצבת למצלמה ו-3 התראות עם סאונד בפורמט 1080×1920 — מוכן מראש בעברית ובאנגלית ל-TikTok LIVE, YouTube Shorts ו-OBS.",
    ctaFree: "הורד ערכה חינמית להתנסות",
    ctaBrowse: "לכל 16+ הערכות",
    spec1Title: "פורמט אנכי 1080×1920",
    spec1Sub: "בנוי במיוחד ללייבים במובייל",
    spec2Title: "עברית ואנגלית כלולות",
    spec2Sub: "הטקסטים וההתראות בשתי השפות",
    spec3Title: "התקנה ב-2 דקות",
    spec3Sub: "עובד ב-TikTok LIVE Studio ו-OBS",
    simAlertLabel: "עוקב חדש!",
    simAlertUser: "נועה הצטרפה ללייב",
    simScreenTitle: "מתחילים בעוד רגע",
    simScreenSub: "תרגישו בבית ותגידו שלום בצ'אט",
    simFooter: "1080×1920 • מסכים מונפשים + התראות סאונד",
    simBtnAlert: "בדוק התראה",
    simBtnScene: "החלף סגנון",
    compatLabel: "תואם ישירות לתוכנות:",
    compareTitle: "הפוך שידור מצלמה רגיל לערוץ שגורם לצופים לעצור",
    compareDesc:
      "צופים שגוללים ב-TikTok LIVE מחליטים תוך פחות משתי שניות אם להישאר. מסך פתיחה מונפש, מסגרת נקייה למצלמה והתראת עוקב עם סאונד משדרים רמה גבוהה מהשנייה הראשונה.",
    comparePt1: "מסכי 'מתחילים בעוד רגע' בתנועה ששומרים על עניין בזמן שצופים מצטרפים.",
    comparePt2: "מסגרת מצלמה אנכית שמתוכננת כך שהצ'אט לא יסתיר לך את הפנים.",
    comparePt3: "3 התראות תואמות עם סאונד (עוקב חדש, מתנה/מנוי, תודה) בעברית ובאנגלית.",
    comparePt4: "עיצוב חמים ונקי שמתאים לכל המשפחה — בלי תבניות עמוסות ומצועצעות.",
    compareCta: "נסה את הערכה החינמית עכשיו",
    stylesTitle: "חמישה עולמות תוכן בלמעלה מ-16 ערכות מוכנות לשידור",
    stylesDesc:
      "בין אם אתה משדר שיחות ולימודים, גיימינג, תוכן למשפחה או מכירות לחנות — בחר את האווירה שמתאימה בדיוק לקהל שלך.",
    catalogTitle: "הקטלוג של Loop & Frame",
    catalogDesc:
      "כל ערכה כוללת מסכים מונפשים 1080×1920, מסגרת מצלמה ו-3 התראות עם סאונד בעברית ובאנגלית. הורדה דיגיטלית מיידית דרך Payhip.",
    kitSpecLine: "אנכי 1080×1920 • מסכים מונפשים • מסגרת למצלמה • 3 התראות",
    kitBuyBtn: "לצפייה ב-Payhip",
    freeBannerTitle: "מתלבט איזו ערכה לבחור? תתחיל מהערכה החינמית.",
    freeBannerDesc:
      "בדוק את האיכות של Loop & Frame ישירות ב-TikTok LIVE Studio או ב-OBS תוך שתי דקות — בחינם, באיכות 9:16 מלאה ובעברית.",
    freeBannerCta: "קבל את הערכה החינמית (₪0)",
    freeBannerStore: "לכל החנות ב-Payhip",
    stepsTitle: "עולים ללייב עם לוק חדש ב-3 צעדים פשוטים",
    stepsDesc: "לא צריך תוכנות עריכה, לא צריך After Effects ולא צריך ניסיון טכני.",
    step1Title: "1. מורידים את הערכה",
    step1Desc: "בוחרים את הערכה החינמית או כל ערכה ($9.90 / $12.90) ב-Payhip ופותחים את תיקיית העברית או האנגלית.",
    step2Title: "2. גוררים ל-OBS או TikTok LIVE Studio",
    step2Desc: "מוסיפים את מסך ההמתנה המונפש כ-Media Source ומניחים את מסגרת המצלמה השקופה מעל הווידאו שלך.",
    step3Title: "3. מחברים את 3 ההתראות ועולים לשידור",
    step3Desc: "טוענים את ההתראות עם הסאונד ל-TikTok LIVE Studio / Streamlabs — וזהו, הערוץ נראה כמו סטודיו.",
    faqTitle: "שאלות נפוצות",
    faq1Q: "האם באמת כל ערכה מגיעה גם בעברית וגם באנגלית?",
    faq1A: "כן! בכל ערכה של Loop & Frame כלולים מסכים והתראות מותאמים גם לעברית (RTL תקין) וגם לאנגלית, כך שאפשר לשדר בכל שפה בלי לרכוש פעמיים.",
    faq2Q: "לאילו תוכנות שידור הערכות מתאימות?",
    faq2A: "הקבצים מגיעים בפורמטים סטנדרטיים (וידאו מונפש 1080×1920, מסגרות PNG שקופות והתראות עם סאונד) ועובדים חלק עם TikTok LIVE Studio, OBS Studio, Streamlabs ו-Prism Live.",
    faq3Q: "האם העיצובים מתאימים גם לעסקים, חנויות ומשפחות?",
    faq3A: "בהחלט. כל הערכות מעוצבות בקו נקי, חמים וידידותי לכל המשפחה ונבדקות ידנית לפני הפרסום — כולל קולקציות ייעודיות לחנויות, יוצרים, ילדים וגיימרים.",
    faq4Q: "אפשר לנסות לפני שקונים?",
    faq4A: "בטח — יש ערכת פתיחה חינמית לגמרי בחנות ה-Payhip כדי שתוכל לבדוק איך זה נראה אצלך בלייב תוך דקות.",
    footerNote: "סטודיו עצמאי לעיצוב לייבים אנכיים בעברית ובאנגלית • הורדה מיידית דרך Payhip."
  }
};

function initSite(defaultLang, assetPrefix) {
  let currentLang = defaultLang || "en";
  let currentCategory = "all";
  let sceneIndex = 0;

  const scenes = [
    { img: `${assetPrefix}mascot-vertical.jpg`, nameEn: "Robo Buddy • Workshop", nameHe: "Robo Buddy • סדנת ממציאים" },
    { img: `${assetPrefix}free-kit-pin.jpg`, nameEn: "Rainy Cafe • Cozy", nameHe: "Rainy Cafe • אווירה חמימה" }
  ];

  const langEnBtn = document.getElementById("lang-en-btn");
  const langHeBtn = document.getElementById("lang-he-btn");
  const phoneBg = document.getElementById("sim-phone-bg");
  const phoneAlert = document.getElementById("sim-alert-toast");
  const btnPreviewAlert = document.getElementById("sim-trigger-alert");
  const btnSwitchScene = document.getElementById("sim-switch-scene");

  function setText(id, val) {
    const el = document.getElementById(id);
    if (el) el.textContent = val;
  }

  function applyLinks() {
    document.querySelectorAll("[data-free-kit-link]").forEach((a) => {
      a.href = buildPayhipUrl(FREE_KIT_PATH, a.dataset.campaign || "free_kit");
    });
    document.querySelectorAll("[data-store-link]").forEach((a) => {
      a.href = buildPayhipUrl(STORE_PATH, a.dataset.campaign || "storefront");
    });
  }

  function renderFilters() {
    const bar = document.getElementById("catalog-filters");
    if (!bar) return;
    bar.innerHTML = "";
    CATEGORIES.forEach((cat) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `filter-btn${cat.id === currentCategory ? " active" : ""}`;
      btn.textContent = currentLang === "he" ? cat.he : cat.en;
      btn.addEventListener("click", () => {
        currentCategory = cat.id;
        renderFilters();
        renderCatalog();
      });
      bar.appendChild(btn);
    });
  }

  function renderCatalog() {
    const grid = document.getElementById("catalog-grid");
    if (!grid) return;
    const t = COPY[currentLang];
    const filtered = currentCategory === "all" ? KITS : KITS.filter((k) => k.category === currentCategory);
    grid.innerHTML = "";
    filtered.forEach((kit) => {
      const catObj = CATEGORIES.find((c) => c.id === kit.category);
      const card = document.createElement("article");
      card.className = "kit-card";
      card.innerHTML = `
        <div class="kit-swatch" style="background:${kit.gradient}">
          <span class="kit-category-tag">${currentLang === "he" ? catObj.he : catObj.en}</span>
          <span class="kit-price-pill">${kit.price}</span>
        </div>
        <div class="kit-body">
          <h3 class="kit-title">${kit.name}</h3>
          <p class="kit-desc">${currentLang === "he" ? kit.he : kit.en}</p>
          <div class="kit-meta">${t.kitSpecLine}</div>
          <a class="btn btn-secondary btn-sm" target="_blank" rel="noopener noreferrer" href="${buildPayhipUrl(kit.path, "kit_" + kit.id)}">
            ${t.kitBuyBtn}
          </a>
        </div>
      `;
      grid.appendChild(card);
    });
  }

  function applyLanguage(lang) {
    currentLang = lang;
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === "he" ? "rtl" : "ltr";

    if (langEnBtn && langHeBtn) {
      langEnBtn.classList.toggle("active", lang === "en");
      langHeBtn.classList.toggle("active", lang === "he");
    }

    const t = COPY[lang];
    Object.keys(t).forEach((key) => {
      setText(`i18n-${key}`, t[key]);
    });

    renderFilters();
    renderCatalog();
  }

  let alertTimer = null;
  function triggerAlertPreview() {
    if (!phoneAlert) return;
    phoneAlert.classList.add("visible");
    clearTimeout(alertTimer);
    alertTimer = setTimeout(() => {
      phoneAlert.classList.remove("visible");
    }, 3000);
  }

  if (langEnBtn) langEnBtn.addEventListener("click", () => applyLanguage("en"));
  if (langHeBtn) langHeBtn.addEventListener("click", () => applyLanguage("he"));

  if (btnPreviewAlert) {
    btnPreviewAlert.addEventListener("click", triggerAlertPreview);
  }

  if (btnSwitchScene && phoneBg) {
    btnSwitchScene.addEventListener("click", () => {
      sceneIndex = (sceneIndex + 1) % scenes.length;
      phoneBg.src = scenes[sceneIndex].img;
    });
  }

  applyLinks();
  applyLanguage(currentLang);
  setTimeout(triggerAlertPreview, 900);
}

window.initLoopFrameSite = initSite;
