# מדריך חיבור Webhook ב־Make או ב־Buffer

המדריך מסביר איך לחבר את `automation/weekly_promo_autopilot.py` (ואת משימת GitHub Actions שב־`.github/workflows/weekly-promo.yml`) אל **Make** ו־**Buffer**, כך שכל פוסט יישמר כברירת מחדל כטיוטה (**Save as Draft**) ולא יתפרסם לפני אישור של אליה.

---

## 1. תנאים מקדימים לפני ההפעלה

1. **מיזוג הענף `real-kits` ל־`main`:**
   תזמון אוטומטי (`on: schedule`) ב־GitHub Actions רץ רק מענף ברירת המחדל (`main`).
2. **פרסום האתר ב־GitHub Pages:**
   מפעילים פעם אחת את **Actions → Publish the site → Run workflow**.
   הזרימה מעתיקה אוטומטית את `marketing/pins/` ואת `marketing/reels/` אל תיקיית `/promo/` באתר, כך שהקישורים ב־`asset_url` נגישים ב־HTTPS עם סוג תוכן (`Content-Type`) תקין לתמונות ולסרטוני MP4 (בניגוד לכתובת `raw.githubusercontent.com`, שמגישה וידאו בלי סוג וידאו וחלק מהשירותים דוחים אותה).
3. **דומיין מותאם אישית (אופציונלי):**
   ברירת המחדל של `asset_url` היא:
   `https://ilyaneoraythebest-alt.github.io/loop-and-frame-promo/promo`
   אם האתר מפורסם תחת דומיין אחר, מגדירים ב־GitHub משתנה (Variable) בשם `PROMO_ASSET_BASE` בכתובת `https://your-domain.com/promo`.

---

## 2. המבנה המדויק שהסקריפט שולח

הסקריפט שולח בקשת `POST` עם כותרת `Content-Type: application/json; charset=utf-8` ו־12 שדות:

### דוגמת תמונה (`asset_type: "image"`)
```json
{
  "brand": "Loop & Frame",
  "post": 1,
  "platform": "Pinterest",
  "language": "EN",
  "kit": "Free Starter Kit",
  "hook": "Free vertical stream starter kit",
  "caption": "A moving opening screen in English and Hebrew, a live frame, a new follower alert and 3 stickers. Free for your own streams.",
  "hashtags": "#FreeStreamOverlay #VerticalStream #OBSStudio",
  "utm_url": "https://payhip.com/b/6PhNH?utm_source=pinterest&utm_medium=social&utm_campaign=post01_free",
  "asset_url": "https://ilyaneoraythebest-alt.github.io/loop-and-frame-promo/promo/pins/free-kit.jpg",
  "asset_type": "image",
  "full_text": "Free vertical stream starter kit\n\nA moving opening screen in English and Hebrew, a live frame, a new follower alert and 3 stickers. Free for your own streams.\n\nhttps://payhip.com/b/6PhNH?utm_source=pinterest&utm_medium=social&utm_campaign=post01_free\n\n#FreeStreamOverlay #VerticalStream #OBSStudio"
}
```

### דוגמת וידאו (`asset_type: "video"`)
```json
{
  "brand": "Loop & Frame",
  "post": 2,
  "platform": "TikTok",
  "language": "HE",
  "kit": "Free Starter Kit",
  "hook": "ערכה חינמית ללייב, גם בעברית",
  "caption": "מסך פתיחה זז, מסגרת לשידור, התראת עוקב חדש ו־3 מדבקות. ההורדה חינם, הקישור בביו.",
  "hashtags": "#לייבטיקטוק #טיקטוקישראל #OBS",
  "utm_url": "https://payhip.com/b/6PhNH?utm_source=tiktok&utm_medium=social&utm_campaign=post02_free",
  "asset_url": "https://ilyaneoraythebest-alt.github.io/loop-and-frame-promo/promo/reels/free-kit-he.mp4",
  "asset_type": "video",
  "full_text": "ערכה חינמית ללייב, גם בעברית\n\nמסך פתיחה זז, מסגרת לשידור, התראת עוקב חדש ו־3 מדבקות. ההורדה חינם, הקישור בביו.\n\nhttps://payhip.com/b/6PhNH?utm_source=tiktok&utm_medium=social&utm_campaign=post02_free\n\n#לייבטיקטוק #טיקטוקישראל #OBS"
}
```

### התאמת הפורמטים ביומן (30 הפוסטים)
| ערך בשדה `platform` | ערך בשדה `asset_type` | פורמט הקובץ ב־`/promo/` |
|---|---|---|
| `Pinterest` | תמיד `image` | `pins/*.jpg` (יחס 2:3) |
| `TikTok` | תמיד `video` | `reels/*.mp4` (9:16) |
| `YouTube Shorts` | תמיד `video` | `reels/*.mp4` (9:16) |
| `Instagram` | `video` או `image` | `reels/*.mp4` (Reels) או `pins/*-4x5.jpg` (תמונות 4:5) |

---

## 3. שלב משותף: יצירת Webhook ב־Make וחיבורו ל־GitHub

1. פותחים Scenario חדש ב־**Make.com**.
2. מוסיפים טריגר **Webhooks → Custom webhook**, לוחצים **Add**, נותנים שם (למשל `Loop & Frame Promo`) ולוחצים **Save**.
3. מעתיקים את כתובת ה־Webhook שנוצרה (`https://hook....make.com/...`).
4. ב־GitHub עוברים אל **Settings → Secrets and variables → Actions → Secrets → New repository secret**:
   * **Name:** `PROMO_WEBHOOK_URL`
   * **Secret:** הכתובת שהועתקה מ־Make.
5. **זיהוי מבנה הנתונים ב־Make (בלי לפרסם כלום):**
   לפני שמחברים מודולי פרסום, לוחצים ב־Make על **Redetermine data structure** (הוא ממתין לבקשה אחת), ואז — רק לאחר אישור של אליה — מריצים ב־GitHub את **Actions → Loop & Frame promo → Run workflow** עם `post_number = 1`.
   ב־Make יופיע `Successfully determined` וכל 12 השדות יהיו זמינים למיפוי.

---

## 4. אפשרות א׳ (מומלצת): Make → Buffer במצב Save as Draft

ל־Buffer אין Incoming Webhook ישיר שמקבל JSON מותאם אישית, ולכן Make משמש כגשר (התוכנית החינמית של Make מספיקה ל־3 פוסטים בשבוע). היתרון של Buffer הוא תמיכה אחידה ב־**Save as Draft** בכל הערוצים.

1. אחרי מודול ה־**Custom webhook** מוסיפים **Flow Control → Router** עם 4 נתיבים לפי `{{1.platform}}`:
   * **נתיב Pinterest:** Filter `platform` Equal to `Pinterest`
   * **נתיב Instagram:** Filter `platform` Equal to `Instagram`
   * **נתיב TikTok:** Filter `platform` Equal to `TikTok`
   * **נתיב YouTube Shorts:** Filter `platform` Equal to `YouTube Shorts`
2. בכל נתיב מחברים מודול **Buffer → Create a Status Update** (או **Create a Post** בהתאם לגרסת המודול ב־Make) וממפים כך:

| שדה ב־Buffer | נתיב Pinterest / YouTube Shorts | נתיב Instagram / TikTok |
|---|---|---|
| **Profile / Channel** | ערוץ Pinterest או YouTube | ערוץ Instagram או TikTok |
| **Action / Mode** | **Save as Draft** *(ברירת מחדל)* | **Save as Draft** *(ברירת מחדל)* |
| **Text** | `{{1.full_text}}` *(כולל את ה־`utm_url`)* | `{{1.hook}}` + שורה ריקה + `{{1.caption}}` + שורה ריקה + `{{1.hashtags}}` *(בלי URL, כי הקישור בביו)* |
| **Media Type** | `{{1.asset_type}}` (`image` ב־Pinterest, `video` ב־YouTube) | `{{1.asset_type}}` (`image` או `video`) |
| **Media URL** | `{{1.asset_url}}` | `{{1.asset_url}}` |
| **Destination Link / Title** *(Pinterest)* | Link: `{{1.utm_url}}`, Title: `{{1.hook}}` | — |

3. שומרים ומפעילים את ה־Scenario ב־Make רק כשאליה מאשר. כל פוסט שיגיע יחכה ב־**Buffer → Drafts** לאישור ולתזמון ידני.

---

## 5. אפשרות ב׳: חיבור ישיר מ־Make לפלטפורמות (ללא Buffer)

> **שימו לב לברירת המחדל של טיוטות:** במודולים הישירים של **Pinterest** ו־**Instagram** ב־Make, ה־API מפרסם מיד ואין בהם מצב `Save as Draft`. לכן אם רוצים טיוטה בכל 4 הערוצים לפני פרסום — עדיף להשתמש ב**אפשרות א׳ (Buffer)**. אם בוחרים בחיבור ישיר, מומלץ להעביר את Pinterest ו־Instagram לטיוטה ב־Buffer או לאישור בטלגרם/מייל, ולהגדיר טיוטה/פרטי ב־YouTube וב־TikTok.

אחרי ה־**Custom webhook** מוסיפים **Router** לפי `{{1.platform}}`:

### 1. YouTube Shorts (`platform` Equal to `YouTube Shorts`)
1. מודול **HTTP → Get a file** עם **URL** = `{{1.asset_url}}` (מוריד את קובץ ה־MP4 מהאתר ל־Make).
2. מודול **YouTube → Upload a Video**:
   * **Title:** `{{1.hook}} #Shorts`
   * **Description:** `{{1.caption}}` + שורה ריקה + `{{1.utm_url}}` + שורה ריקה + `{{1.hashtags}}`
   * **File / Data:** הפלט ממודול `HTTP: Get a file`
   * **Privacy Status:** **`Private`** *(ברירת מחדל — מתפקד כטיוטה עד שאליה משנה ל־Public)*

### 2. TikTok (`platform` Equal to `TikTok`)
* מומלץ להשתמש במודול העלאה כטיוטה (**Upload to Inbox / Drafts**) או להעביר ל־Buffer במצב **Save as Draft**:
  * **Video URL:** `{{1.asset_url}}`
  * **Caption:** `{{1.hook}}` + שורה ריקה + `{{1.caption}}` + שורה ריקה + `{{1.hashtags}}`

### 3. Pinterest (`platform` Equal to `Pinterest`)
* כל פוסטי Pinterest ביומן הם `asset_type = image`.
* אם רוצים **Save as Draft**: לנתב למודול **Buffer** במצב `Save as Draft` (כמו באפשרות א׳).
* לפרסום ישיר (רק לאחר אישור מפורש של אליה) — מודול **Pinterest → Create a Pin**:
  * **Board:** הלוח הרצוי
  * **Title:** `{{1.hook}}`
  * **Description:** `{{1.caption}} {{1.hashtags}}`
  * **Link:** `{{1.utm_url}}`
  * **Image URL:** `{{1.asset_url}}`

### 4. Instagram (`platform` Equal to `Instagram`)
* מומלץ לנתב ל־**Buffer** במצב **Save as Draft** כדי לא לפרסם ישירות בלי בדיקה.
* לפרסום ישיר (רק לאחר אישור מפורש), מפצלים לשני תתי־נתיבים לפי `{{1.asset_type}}`:
  * **`asset_type` Equal to `video`** ← **Instagram for Business → Create a Reel Post**:
    * **Video URL:** `{{1.asset_url}}`
    * **Caption:** `{{1.hook}}` + שורה ריקה + `{{1.caption}}` + שורה ריקה + `{{1.hashtags}}`
  * **`asset_type` Equal to `image`** ← **Instagram for Business → Create a Photo Post**:
    * **Photo URL:** `{{1.asset_url}}` *(התמונות ביומן כבר ביחס 4:5 המתאים ל־Instagram)*
    * **Caption:** `{{1.hook}}` + שורה ריקה + `{{1.caption}}` + שורה ריקה + `{{1.hashtags}}`

---

## 6. שליטה, בדיקה ועצירה

* **צפייה בכל תאריכי התור (ללא שליחה):**
  ```bash
  python3 automation/weekly_promo_autopilot.py --plan
  ```
* **שינוי תאריך ההתחלה:** ב־GitHub תחת **Settings → Secrets and variables → Actions → Variables** מגדירים `PROMO_START_DATE` בפורמט `YYYY-MM-DD` (ברירת המחדל היא `2027-01-03`).
* **עצירה מיידית של כל השליחות:** מוחקים את הסוד `PROMO_WEBHOOK_URL` ב־GitHub (או מכבים את ה־Scenario ב־Make). בלי `PROMO_WEBHOOK_URL`, הסקריפט רץ ב־Dry Run ולא שולח דבר.
