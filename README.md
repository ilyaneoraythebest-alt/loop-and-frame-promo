# Loop & Frame: האתר והקידום

חבילת הקידום של [Loop & Frame](https://payhip.com/LoopFrame): 39 עולמות, 6 דמויות וערכה חינמית.

> **המאגר ציבורי.** לא מעלים לכאן קובצי ערכות (ZIP, WebM, מסכים מלאים), כי כל אחד יוכל להוריד מוצר בתשלום. התמונות והסרטונים כאן הם תצוגה מקדימה בלבד.

| תיקייה | מה יש בה |
|---|---|
| `data/kits.json` | מקור אחד לכל 45 הערכות: שם, מחיר, קישור ותיאור בעברית ובאנגלית |
| `site/` | אתר בעברית ובאנגלית, 92 עמודים: דף בית ועמוד לכל ערכה בכל שפה |
| `marketing/reels/` | סרטוני 9:16 מהקבצים האמיתיים של הערכות |
| `marketing/pins/` | תמונות 2:3 ל־Pinterest |
| `marketing/social_calendar_30days.csv` | 30 פוסטים לפי הסדר |
| `marketing/payhip_5min_fix_pack.md` | noindex, כותרות, וטקסט alt לכל המוצרים |
| `marketing/community_posts_en_he.md` | פוסטים לקהילות |
| `automation/` | בניית האתר ושליחת הפוסטים |

## פרסום האתר ב־GitHub Pages

1. Settings, ואז Pages, ותחת Source לבחור **GitHub Actions**.
2. Actions, ואז **Publish the site**, ואז Run workflow.

הכתובת נכנסת לבד לכל העמודים, ל־sitemap ול־robots. אחרי הפרסום מוסיפים את האתר ב־Google Search Console ושולחים את `sitemap.xml`.

## עדכון ערכה

משנים את `data/kits.json`, ואז: `python3 automation/build_site.py`

## פוסטים אוטומטיים

כל עוד לא הוגדר סוד בשם `PROMO_WEBHOOK_URL`, שום דבר לא נשלח. אחרי שמגדירים אותו (Settings, Secrets and variables, Actions), נשלח פוסט אחד בכל יום ראשון, שלישי וחמישי, לפי הסדר, לא בחג ולא בערב חג.

- הפוסטים לוקחים תמונות וסרטונים מהאתר שפורסם, ולכן קודם מפרסמים את האתר.
- משתנה `PROMO_START_DATE`: תאריך ההתחלה. ברירת המחדל היא 2027-01-03.
- `python3 automation/weekly_promo_autopilot.py --plan` מציג את כל התאריכים.
