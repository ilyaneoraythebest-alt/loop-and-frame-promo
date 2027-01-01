#!/usr/bin/env python3
"""Builds the bilingual Loop & Frame site from data/kits.json.

    python3 automation/build_site.py                      # default address (GitHub Pages)
    SITE_URL=https://example.com python3 automation/build_site.py

Everything a search engine should read is written straight into the HTML. JavaScript only
filters the catalogue and runs the phone preview.
"""
import html
import json
import os
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
URL = os.environ.get("SITE_URL", "https://ilyaneoraythebest-alt.github.io/loop-and-frame-promo").rstrip("/")
KITS = json.loads((ROOT / "data" / "kits.json").read_text(encoding="utf-8"))
CODE = {k["id"]: k for k in KITS}
STORE, FREE, YT = "LoopFrame", "b/6PhNH", "https://www.youtube.com/@LoopAndFrame"
SIM = ["little-dragon", "neon-skyline", "rainy-cafe", "study-owl", "flower-shop", "space-station"]
SIM_ROOM = {"little-dragon": "day", "study-owl": "day", "flower-shop": "day"}
CATS = [("games", "Games", "גיימינג"), ("kids", "Kids and family", "ילדים ומשפחה"), ("cozy", "Talk, study and events", "שיחה, לימוד ואירועים"),
        ("shops", "Shops and creators", "חנויות ויוצרים"), ("characters", "Moving characters", "דמויות זזות")]
e = html.escape


def pay(path, campaign):
    return e(f"https://payhip.com/{path}?utm_source=loopframe_site&utm_medium=referral&utm_campaign={campaign}")


T = {
    "en": dict(
        dir="ltr", locale="en_US", other="he", other_label="עברית", kits="Kits", compare="On air", setup="Setup", faq="Questions", free="Get the free kit",
        title="Animated Vertical Stream Overlay Kits | Loop & Frame",
        desc="45 animated overlay kits for vertical live streams: moving screens, a live frame, alerts and music, in English and Hebrew. Free starter kit.",
        eye="Vertical live streams, 1080×1920", h1="Moving screens for your vertical live",
        lead="Opening, break and ending screens, a transparent live frame, 3 alerts with sounds and background music. 39 worlds and 6 characters, each in English and Hebrew.",
        browse="See all 45 kits", s1=("From $9.90", "One payment per kit"), s2=("English and Hebrew", "Both languages in every kit"), s3=("Tested in OBS Studio", "Every file loaded and played"),
        sim_open="Opening screen", sim_air="On air", sim_alert="Show an alert", sim_next="Next kit", sim_note="Real files from the kit",
        works="Works with software that accepts MP4, WebM or PNG, such as", apps=["OBS Studio", "Streamlabs Desktop", "TikTok LIVE Studio"],
        c_h="The same room, with a live frame", c_p="The frame and the alerts have transparent backgrounds, so they sit on top of your own camera. The strip at the top is for your name.",
        c_l=["Opening, break and ending screens that loop smoothly", "A live frame that moves, as WebM and PNG", "New follower, thank you and great job alerts, with a short sound for each", "Two background music loops, made for the waiting and break screens", "Name Maker: type your name and download it as a transparent picture"],
        before="Camera only", after="With a kit", cat_h="Choose your world", cat_p="Every picture here is a real screen from the kit. Open a kit to see all its screens.", all="All", view="See the kit", buy="Buy on Payhip",
        f_h="Try it first, free", f_p="The free starter kit has a moving opening screen in English and Hebrew, a live frame, a new follower alert (without sound) and 3 stickers. You may use it on your own streams, also if they are monetized.",
        f_b="Download the free kit", store="Visit the store", st_h="Three steps to your first live", st_p="A setup guide in English and Hebrew is inside every paid kit.",
        steps=[("Download", "Get the kit from Payhip and open the files on your computer."), ("Add the screens", "In OBS Studio add a Media Source, choose the opening screen and turn Loop on."), ("Add the frame and alerts", "Put the live frame above your camera and connect the alerts in the alert tool you use.")],
        q=[("Are English and Hebrew both included?", "Yes. The opening, break and ending screens and the alerts come in both languages. There is also a blank version for your own text."),
           ("Which programs does it work with?", "Any streaming software that accepts MP4, WebM or PNG files, such as OBS Studio, Streamlabs Desktop and TikTok LIVE Studio. We tested every file in OBS Studio."),
           ("Can I use it from a phone?", "You need a streaming app that places images and videos over the camera. The TikTok app on its own has no overlay layer."),
           ("Do I pay every month?", "No. You pay once for each kit. The license covers one streamer or channel, also for monetized streams."),
           ("How were the kits made?", "The pictures, characters and music were made with AI tools from our own creative direction, then selected, adjusted and tested by us.")],
        foot="Animated kits for vertical live streams. Digital downloads through Payhip.", yt="YouTube channel", back="All kits", what="What is in the kit",
        inc=["3 moving screens in English and Hebrew: Starting Soon, Be Right Back, Ending (MP4, 1080×1920, 10 seconds)", "A blank moving screen for your own text", "A moving live frame with a transparent background (WebM and PNG)", "3 moving alerts in English, Hebrew and blank (WebM and PNG)", "3 short alert sounds (WAV and MP3)", "2 background music loops (MP3)", "Name Maker and still pictures of every screen", "Setup guide in English and Hebrew (PDF)"],
        incc=["The character waves, thinks and cheers on the screens", "7 stickers, 7 emotes and 7 large transparent poses", "The character holding an empty sign for your own message"],
        screens_alt="The four moving screens of {n}", alerts_alt="The alerts and the live frame of {n}", kt="{n}: Animated Vertical Stream Overlay Kit | Loop & Frame", more="More kits like this", poster="{n} animated vertical stream overlay, opening screen"),
    "he": dict(
        dir="rtl", locale="he_IL", other="en", other_label="English", kits="ערכות", compare="בשידור", setup="התקנה", faq="שאלות", free="ערכה חינם",
        title="עיצוב ללייב בעברית: ערכות אנכיות זזות | Loop & Frame",
        desc="45 ערכות עיצוב זזות ללייב אנכי (1080×1920) בעברית ובאנגלית: מסכי פתיחה, הפסקה וסיום, מסגרת לשידור, 3 התראות עם צליל ומוזיקת רקע. יש ערכה חינם.",
        eye="לשידורי לייב אנכיים, 1080×1920", h1="מסכים זזים ללייב שלך, בעברית",
        lead="מסכי פתיחה, הפסקה וסיום, מסגרת שקופה לשידור, 3 התראות עם צליל ומוזיקת רקע. 39 עולמות ו־6 דמויות, כל אחת בעברית ובאנגלית.",
        browse="לכל 45 הערכות", s1=("החל מ־<bdi>$9.90</bdi>", "תשלום אחד לכל ערכה"), s2=("עברית ואנגלית", "שתי השפות בכל ערכה"), s3=("נבדק ב־OBS Studio", "כל קובץ נטען ונוגן"),
        sim_open="מסך פתיחה", sim_air="בשידור", sim_alert="הצגת התראה", sim_next="הערכה הבאה", sim_note="קבצים אמיתיים מהערכה",
        works="מתאים לתוכנות שמקבלות MP4, WebM או PNG, כמו", apps=["OBS Studio", "Streamlabs Desktop", "TikTok LIVE Studio"],
        c_h="אותו חדר, עם מסגרת לשידור", c_p="המסגרת וההתראות באות עם רקע שקוף, ולכן הן מונחות מעל המצלמה שלך. הפס העליון מיועד לשם שלך.",
        c_l=["מסכי פתיחה, הפסקה וסיום שחוזרים בצורה חלקה", "מסגרת זזה לשידור, בקובצי WebM ו־PNG", "התראות עוקב חדש, תודה וכל הכבוד, עם צליל קצר לכל אחת", "שני לחני רקע למסך ההמתנה ולהפסקה", "מחולל שמות: מקלידים שם ומורידים אותו כתמונה שקופה"],
        before="מצלמה בלבד", after="עם ערכה", cat_h="בחירת עולם", cat_p="כל תמונה כאן היא מסך אמיתי מהערכה. פותחים ערכה כדי לראות את כל המסכים שלה.", all="הכול", view="לערכה", buy="לקנייה ב־Payhip",
        f_h="קודם מנסים, בחינם", f_p="בערכה החינמית יש מסך פתיחה זז בעברית ובאנגלית, מסגרת לשידור, התראת עוקב חדש (בלי צליל) ו־3 מדבקות. מותר להשתמש בה בשידורים שלך, גם אם הם מכניסים כסף.",
        f_b="להורדת הערכה החינמית", store="לחנות", st_h="שלושה צעדים ללייב הראשון", st_p="בכל ערכה בתשלום יש מדריך התקנה בעברית ובאנגלית.",
        steps=[("מורידים", "מורידים את הערכה מ־Payhip ופותחים את הקבצים במחשב."), ("מוסיפים את המסכים", "ב־OBS Studio מוסיפים Media Source, בוחרים את מסך הפתיחה ומפעילים Loop."), ("מוסיפים מסגרת והתראות", "מניחים את המסגרת מעל המצלמה ומחברים את ההתראות בכלי ההתראות שלך.")],
        q=[("יש גם עברית וגם אנגלית?", "כן. מסכי הפתיחה, ההפסקה והסיום וגם ההתראות באים בשתי השפות. יש גם גרסה ריקה לטקסט שלך."),
           ("לאילו תוכנות זה מתאים?", "לכל תוכנת שידור שמקבלת קובצי MP4, WebM או PNG, כמו OBS Studio, Streamlabs Desktop ו־TikTok LIVE Studio. את כל הקבצים בדקנו ב־OBS Studio."),
           ("אפשר להשתמש מהטלפון?", "צריך אפליקציית שידור שמניחה תמונות וסרטונים מעל המצלמה. באפליקציית TikTok עצמה אין שכבה כזאת."),
           ("משלמים כל חודש?", "לא. משלמים פעם אחת על כל ערכה. הרישיון הוא למשדר אחד או לערוץ אחד, גם לשידורים שמכניסים כסף."),
           ("איך הערכות נוצרו?", "התמונות, הדמויות והמוזיקה נוצרו בכלי בינה מלאכותית לפי הכיוון היצירתי שלנו, ואז נבחרו, הותאמו ונבדקו על ידינו.")],
        foot="ערכות זזות לשידורי לייב אנכיים. הורדה דיגיטלית דרך Payhip.", yt="ערוץ יוטיוב", back="כל הערכות", what="מה יש בערכה",
        inc=["3 מסכים זזים בעברית ובאנגלית: פתיחה, הפסקה וסיום (MP4, 1080×1920, 10 שניות)", "מסך זז ריק לטקסט שלך", "מסגרת זזה לשידור עם רקע שקוף (WebM ו־PNG)", "3 התראות זזות בעברית, באנגלית ובגרסה ריקה (WebM ו־PNG)", "3 צלילי התראה קצרים (WAV ו־MP3)", "2 לחני רקע (MP3)", "מחולל שמות ותמונות של כל המסכים", "מדריך התקנה בעברית ובאנגלית (PDF)"],
        incc=["הדמות מנופפת, חושבת ושמחה במסכים", "7 מדבקות, 7 אימוג׳ים ו־7 תנוחות גדולות עם רקע שקוף", "הדמות מחזיקה שלט ריק להודעה שלך"],
        screens_alt="ארבעת המסכים הזזים של {n}", alerts_alt="ההתראות והמסגרת של {n}", kt="{n}: ערכת עיצוב זזה ללייב אנכי בעברית | Loop & Frame", more="עוד ערכות באותו סגנון", poster="{n}, עיצוב זז ללייב אנכי, מסך פתיחה"),
}
LOGO = '<svg class="brand-logo-svg" viewBox="0 0 40 40" fill="none" aria-hidden="true"><path d="M9 13V9H13M27 9H31V13M31 27V31H27M13 31H9V27" stroke="#0D9488" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.5 23.5C12.5 23.5 11 22 11 20C11 18 12.5 16.5 14.5 16.5C17.2 16.5 19.2 23.5 25.5 23.5C27.5 23.5 29 22 29 20C29 18 27.5 16.5 25.5 16.5C22.8 16.5 20.8 23.5 14.5 23.5Z" stroke="#F59E0B" stroke-width="2.8" stroke-linecap="round"/></svg>'


def nm(k, L):
    return k["name"] if L == "en" else k["name_he"]


def path(L, kid=None):
    return ("he/" if L == "he" else "") + (f"kits/{kid}/" if kid else "")


def head(L, r, title, desc, kid, image, ld):
    t = T[L]
    alt = "".join(f'<link rel="alternate" hreflang="{h}" href="{URL}/{path(l, kid)}">' for h, l in (("en", "en"), ("he", "he"), ("x-default", "en")))
    return f"""<!DOCTYPE html>
<html lang="{L}" dir="{t['dir']}">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{URL}/{path(L, kid)}">{alt}
<meta property="og:type" content="website"><meta property="og:site_name" content="Loop &amp; Frame"><meta property="og:locale" content="{t['locale']}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{URL}/{path(L, kid)}">
<meta property="og:image" content="{URL}/media/p/{image}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}media/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;700;800&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}styles.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="site-header"><div class="container header-inner">
<a class="brand-mark" href="{r}{path(L)}">{LOGO}<span>Loop &amp; Frame</span></a>
<nav class="nav-links" aria-label="{'Main' if L == 'en' else 'ניווט ראשי'}"><a href="{r}{path(L)}#catalog">{t['kits']}</a><a href="{r}{path(L)}#compare">{t['compare']}</a><a href="{r}{path(L)}#setup">{t['setup']}</a><a href="{r}{path(L)}#faq">{t['faq']}</a></nav>
<div class="header-actions"><a class="lang-link" hreflang="{t['other']}" lang="{t['other']}" href="{r}{path(t['other'], kid)}">{t['other_label']}</a><a class="btn btn-primary btn-sm" href="{pay(FREE, 'header_free')}">{t['free']}</a></div>
</div></header>
<main>"""


def foot(L, r, script="", kid=None):
    t = T[L]
    return f"""</main>
<footer class="site-footer"><div class="container footer-inner"><div><strong>Loop &amp; Frame</strong><br><span>{t['foot']}</span></div>
<div class="footer-links"><a href="{pay(STORE, 'footer_store')}">{t['store']}</a><a href="{pay(FREE, 'footer_free')}">{t['free']}</a><a href="{YT}">{t['yt']}</a><a hreflang="{t['other']}" href="{r}{path(t['other'], kid)}">{t['other_label']}</a></div></div></footer>
{script}</body></html>
"""


def card(L, r, k):
    t = T[L]
    n = nm(k, L)
    sub = f'<span class="kit-sub">{e(k["name"])}</span>' if L == "he" else ""
    return f"""<article class="kit-card" data-cat="{k['category']}"><a class="kit-shot" href="{r}{path(L, k['id'])}"><img src="{r}media/p/{k['id']}-{L}.webp" alt="{e(t['poster'].format(n=n))}" loading="lazy" width="540" height="960"><video data-src="{r}media/v/{k['id']}-{L}.mp4" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video><span class="kit-price-pill">${k['price']}</span></a>
<div class="kit-body"><h3 class="kit-title"><a href="{r}{path(L, k['id'])}">{e(n)}</a></h3>{sub}<p class="kit-desc">{e(k['en'] if L == 'en' else k['he'])}</p></div></article>"""


def home(L):
    t, r = T[L], "" if L == "en" else "../"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "name": "Loop & Frame", "url": f"{URL}/", "logo": f"{URL}/media/icon.png", "sameAs": ["https://payhip.com/LoopFrame", YT]},
        {"@type": "ItemList", "name": t["cat_h"], "numberOfItems": len(KITS), "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{URL}/{path(L, k['id'])}", "name": nm(k, L)} for i, k in enumerate(KITS)]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["q"]]}]}
    sim = [{"id": i, "n": nm(CODE[i], L), "room": SIM_ROOM.get(i, "night")} for i in SIM]
    s0 = SIM[0]
    room = lambda b: f"{r}media/sim/room-{b}.webp"
    out = head(L, r, t["title"], t["desc"], None, "free-kit-og.jpg", ld)
    out += f"""
<section class="hero"><div class="container hero-grid"><div>
<p class="hero-eyebrow">{t['eye']}</p><h1>{t['h1']}</h1><p class="hero-lead">{t['lead']}</p>
<div class="hero-ctas"><a class="btn btn-primary" href="{pay(FREE, 'hero_free')}">{t['f_b']}</a><a class="btn btn-secondary" href="#catalog">{t['browse']}</a></div>
<div class="hero-specs">{''.join(f'<div class="hero-spec-item"><strong>{a}</strong><span>{b}</span></div>' for a, b in (t['s1'], t['s2'], t['s3']))}</div></div>
<div class="sim-wrapper"><div class="phone-stage" id="sim" data-r="{r}" data-l="{L}" data-kits='{e(json.dumps(sim, ensure_ascii=False), quote=True)}'>
<img class="sim-room" id="sim-room" src="{room('day')}" alt="" hidden><video id="sim-video" src="{r}media/v/{s0}-{L}.mp4" poster="{r}media/p/{s0}-{L}.webp" autoplay muted loop playsinline></video>
<img class="sim-frame" id="sim-frame" src="{r}media/sim/{s0}-frame.webp" alt="" hidden><img class="sim-alert" id="sim-alert" src="{r}media/sim/{s0}-alert-{L}.webp" alt="{'New follower alert' if L == 'en' else 'התראת עוקב חדש'}"></div>
<p class="sim-name"><strong id="sim-name" aria-live="polite">{e(sim[0]['n'])}</strong> <span>{t['sim_note']}</span></p>
<div class="sim-controls"><button type="button" class="sim-chip" id="sim-mode" data-open="{t['sim_open']}" data-air="{t['sim_air']}">{t['sim_air']}</button><button type="button" class="sim-chip" id="sim-show">{t['sim_alert']}</button><button type="button" class="sim-chip" id="sim-next">{t['sim_next']}</button></div></div>
</div></section>
<section class="compat-strip"><div class="container compat-inner"><span class="compat-label">{t['works']}</span><div class="compat-list">{''.join(f'<span>{a}</span>' for a in t['apps'])}</div></div></section>
<section class="section" id="compare"><div class="container media-feature"><div class="pair"><figure><div class="phone-still"><img src="{room('night')}" alt="{t['before']}" loading="lazy" width="540" height="960"></div><figcaption>{t['before']}</figcaption></figure>
<figure><div class="phone-still"><img src="{room('night')}" alt="{t['after']}" loading="lazy" width="540" height="960"><img class="over" src="{r}media/sim/neon-skyline-frame.webp" alt="" loading="lazy"><img class="over al" src="{r}media/sim/neon-skyline-alert-{L}.webp" alt="" loading="lazy"></div><figcaption>{t['after']}: {e(nm(CODE['neon-skyline'], L))}</figcaption></figure></div>
<div><h2>{t['c_h']}</h2><p>{t['c_p']}</p><ul class="feature-points">{''.join(f'<li><span class="check-dot" aria-hidden="true">✓</span><span>{x}</span></li>' for x in t['c_l'])}</ul></div></div></section>
<section class="section section-alt" id="catalog"><div class="container"><div class="section-header"><h2>{t['cat_h']}</h2><p>{t['cat_p']}</p></div>
<div class="filter-bar" role="group" aria-label="{t['cat_h']}"><button type="button" class="filter-btn active" aria-pressed="true" data-f="all">{t['all']} ({len(KITS)})</button>{''.join(f'<button type="button" class="filter-btn" aria-pressed="false" data-f="{c}">{en if L == "en" else he} ({sum(k["category"] == c for k in KITS)})</button>' for c, en, he in CATS)}</div>
<div class="catalog-grid">{''.join(card(L, r, k) for k in KITS)}</div></div></section>
<section class="section section-dark"><div class="container"><div class="free-kit-card"><div class="free-kit-visual"><img src="{r}media/p/free-kit-og.jpg" alt="{t['f_h']}" loading="lazy" width="1200" height="900"></div><div class="free-kit-content"><h2>{t['f_h']}</h2><p>{t['f_p']}</p><div class="hero-ctas" style="margin:0"><a class="btn btn-amber" href="{pay(FREE, 'bottom_free')}">{t['f_b']}</a><a class="btn btn-secondary" href="{pay(STORE, 'bottom_store')}">{t['store']}</a></div></div></div></div></section>
<section class="section" id="setup"><div class="container"><div class="section-header"><h2>{t['st_h']}</h2><p>{t['st_p']}</p></div><ol class="steps-grid">{''.join(f'<li class="step-card"><div class="step-num">{i + 1}</div><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(t['steps']))}</ol></div></section>
<section class="section section-alt" id="faq"><div class="container"><div class="section-header"><h2>{t['faq']}</h2></div><div class="faq-list">{''.join(f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(t['q']))}</div></div></section>"""
    return out + foot(L, r, f'<script src="{r}site.js" defer></script>\n')


def kit_page(L, k):
    t, r, n = T[L], "../../" if L == "en" else "../../../", nm(k, L)
    line = k["en"] if L == "en" else k["he"]
    desc = f"{line} " + ("Moving screens in English and Hebrew, a live frame, 3 alerts and music. $" + k["price"] + "." if L == "en" else f"מסכים זזים בעברית ובאנגלית, מסגרת לשידור, 3 התראות ומוזיקה. ${k['price']}.")
    if len(desc) > 158:
        desc = f"{line} " + (f"Moving screens, live frame, alerts and music. ${k['price']}." if L == "en" else f"מסכים זזים, מסגרת, התראות ומוזיקה. ${k['price']}.")
    buy = pay("b/" + k["code"], "kit_" + k["id"])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": f"{k['name']} Animated Stream Overlay Kit" if L == "en" else f"{k['name_he']} ({k['name']}): ערכת עיצוב זזה ללייב אנכי", "description": line, "image": [f"{URL}/media/p/{k['id']}-og.jpg"], "brand": {"@type": "Brand", "name": "Loop & Frame"},
         "offers": {"@type": "Offer", "price": k["price"], "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": f"https://payhip.com/b/{k['code']}"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Loop & Frame", "item": f"{URL}/{path(L)}"}, {"@type": "ListItem", "position": 2, "name": n, "item": f"{URL}/{path(L, k['id'])}"}]}]}
    inc = (t["incc"] if k["category"] == "characters" else []) + t["inc"]
    same = [x for x in KITS if x["category"] == k["category"]]
    i = same.index(k)
    more = (same[i + 1:] + same[:i])[:4]
    sub = f'<p class="kit-sub big">{e(k["name"])}</p>' if L == "he" else ""
    return head(L, r, t["kt"].format(n=n), desc, k["id"], f"{k['id']}-og.jpg", ld) + f"""
<section class="kit-hero"><div class="container kit-grid"><div class="phone-stage"><video src="{r}media/v/{k['id']}-{L}.mp4" poster="{r}media/p/{k['id']}-{L}.webp" autoplay muted loop playsinline aria-label="{e(t['poster'].format(n=n))}"></video></div>
<div><a class="back" href="{r}{path(L)}#catalog">{t['back']}</a><h1>{e(n)}</h1>{sub}<p class="hero-lead">{e(line)}</p><p class="price">${k['price']}</p><div class="hero-ctas"><a class="btn btn-primary" href="{buy}">{t['buy']}</a><a class="btn btn-secondary" href="{pay(FREE, 'kit_free')}">{t['f_b']}</a></div>
<h2 class="small">{t['what']}</h2><ul class="feature-points">{''.join(f'<li><span class="check-dot" aria-hidden="true">✓</span><span>{x}</span></li>' for x in inc)}</ul></div></div></section>
<section class="section section-alt"><div class="container wide-shots"><img src="{r}media/p/{k['id']}-screens.webp" alt="{e(t['screens_alt'].format(n=n))}" loading="lazy" width="1200" height="900"><img src="{r}media/p/{k['id']}-alerts.webp" alt="{e(t['alerts_alt'].format(n=n))}" loading="lazy" width="1200" height="900"></div></section>
<section class="section"><div class="container"><div class="section-header"><h2>{t['more']}</h2></div><div class="catalog-grid">{''.join(card(L, r, x) for x in more)}</div></div></section>""" + foot(L, r, f'<script src="{r}site.js" defer></script>\n', k["id"])


def main():
    pages = []
    for L in ("en", "he"):
        for kid in [None] + [k["id"] for k in KITS]:
            f = SITE / path(L, kid) / "index.html"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(home(L) if kid is None else kit_page(L, CODE[kid]), encoding="utf-8")
            pages.append((L, kid))
    alt = lambda kid: "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{URL}/{path(l, kid)}"/>' for l in ("en", "he")) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{URL}/{path("en", kid)}"/>'
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(f"<url><loc>{URL}/{path(L, kid)}</loc><lastmod>{date.today()}</lastmod>{alt(kid)}</url>" for L, kid in pages) + "\n</urlset>\n", encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    print(len(pages), "pages for", URL)


if __name__ == "__main__":
    main()
