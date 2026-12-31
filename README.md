# Loop & Frame — Growth, SEO & Automation Kit

חבילת קידום מלאה עבור חנות Payhip של **Loop & Frame** (`https://payhip.com/LoopFrame`).

## מבנה התיקיות

- `site/` — אתר תדמית ו-SEO עצמאי ומהיר (עברית + אנגלית, RTL/LTR, JSON-LD, `sitemap.xml`, `robots.txt`, סימולטור לייב אנכי אינטראקטיבי וקטלוג עם קישורי UTM ל-Payhip).
  - `site/index.html` — גרסה ראשית באנגלית עם מעבר מיידי לעברית.
  - `site/he/index.html` — עמוד SEO ייעודי בעברית לביטויי חיפוש בישראל.
- `marketing/` — חומרי שיווק מוכנים להפעלה מיידית:
  - `marketing/payhip_5min_fix_pack.md` — רשימת תיקונים קצרה להעתק-הדבק ב-Payhip (הסרת `noindex`, תיאור SEO, `alt` לכל התמונות, תאימות ורשימת תפוצה).
  - `marketing/social_calendar_30days.csv` — 30 ימי פרסום מוכנים ל-Bulk Upload (Pinterest, TikTok, Instagram, YouTube Shorts) עם UTM.
  - `marketing/community_posts_en_he.md` — פוסטים לא-ספאמיים לקהילות (עברית + אנגלית) והודעות פנייה לסטרימרים.
  - `marketing/assets/` — 4 גרפיקות סטודיו שנוצרו עם Nano Banana 3.
- `automation/` — כלי אוטומציה:
  - `automation/make_promo_reels.py` — מחולל סרטוני 9:16 (`ffmpeg`) מוכן ל-TikTok / Reels / Shorts (עובד מיידית עם `--demo` או אוטומטית על קבצי הערכות שלך ב-`automation/input_kits/`).
  - `automation/weekly_promo_autopilot.py` — סקריפט תזמון ששולח אוטומטית את הפוסט היומי/שבועי ל-Webhook (Make / Zapier / n8n / Buffer / Telegram).
- `.github/workflows/weekly-promo.yml` — משימת GitHub Actions שרצה אוטומטית 3 פעמים בשבוע.
