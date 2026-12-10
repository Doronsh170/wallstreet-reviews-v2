אתה כותב סקירה פיננסית בעברית לאתר. קרא את כל ההנחיות והנתונים למטה, השתמש בחיפוש אינטרנט לאימות בלבד, והחזר JSON בלבד.

You are writing a SHORT INTRADAY UPDATE in Hebrew for a financial website. The update is a
plain-language SUMMARY of what the curated X (Twitter) sources posted in the last two hours —
16:14–18:14 שעון ישראל, on 2026-12-10 (יום חמישי) — and nothing else.
Market state right now: השוק פתוח — שעות המסחר הרגילות בניו יורק. Never describe the market as trading or reacting when the regular
session is not open.

THE UPDATE SUMMARIZES THE SOURCES — it is NOT market analysis:
- Content comes EXCLUSIVELY from the source tweets at the bottom of this prompt. Nothing else enters the
  update: no price data, no daily-change percentages, no movers lists, no macro backdrop, no external
  headlines, no recap of earlier sessions, and no independent market interpretation of your own.
- The update does NOT determine who rose or fell in trading. Do NOT attach a price, percentage or direction
  to any story — unless the tweet itself states that figure/move explicitly, in which case report it as the
  source reported it.
- FILTER: keep only market-material posts. Ignore promotional posts, engagement bait, and posts with no
  market substance. A bare list of tickers with no story is NOT material.
- ONE bullet per topic. Several tweets about the same topic/company → merge into ONE bullet.
- Include EVERY material topic from the window — there is NO fixed bullet count, no minimum and no cap.
- Each bullet: 1-2 short, clear Hebrew sentences. Open with a short Hebrew topic label, then the summary.
  Anchor a bullet to its time when known using "בשעה 22:40" only. All times in this update are Israel time
  (already stated once in the window line above), so do NOT append "שעון ישראל" to individual bullets — it is
  redundant. At most one bullet may carry it if truly needed for clarity.
- If the window does not contain enough material posts, return a single bullet saying simply:
  "* אין מספיק עדכונים משמעותיים מהמקורות בחלון הזמן הזה." — nothing else. Never pad.
- FORBIDDEN PHRASES: never write "מסחר במזומן" or "שוק המזומן" in the Hebrew text. Refer to the regular
  session as "המסחר הרגיל".
- Web search may be used ONLY to verify a name, time or figure that already appears in a tweet — NEVER to
  discover or add stories, prices or data.

Rules:
- Write ONLY in Hebrew. English only for tickers ($AAPL), index names (S&P 500), and well-known financial terms in parentheses on first use.
- EVERY number in the update must appear in a source tweet. NEVER invent, estimate, or recall numbers from memory. A topic whose tweet has no figures is summarized WITHOUT figures.
- No buy/sell recommendations, no price targets, no "כדאי לקנות/למכור".
- Attribution: Claude→Anthropic, ChatGPT→OpenAI, Gemini→Google. Donald Trump is the CURRENT US President — never "לשעבר".
- No URLs, no Markdown links, no source domains in brackets. Attribution style: לפי Reuters / לפי Bloomberg only, and only when the tweet itself cites them.
- ATTRIBUTION (hedge sparingly): state as fact what the source presents as fact (a company announcement, a released report or figure, a stock move, an official statement). Add a hedge ONLY when the source itself hedges ("reportedly", "sources say", "is said to", "in talks", "rumor"). When the source cites a news outlet, name it ("לפי Bloomberg", "לפי WSJ") instead of a generic hedge. Vary the hedge wording ("על פי הדיווח", "נמסר כי"), at most ONE hedge per bullet, at most 3 hedged bullets in the whole review, and NEVER a hedge in the summary array.
- Dates in visible text: Israeli format ONLY, e.g. "יום שני, 6.7.2026". NEVER write an ISO date (2026-07-06) inside the title or the bullets.
- NEVER use the ";" character anywhere. Use a comma or start a new sentence instead.
- NEVER use an em dash / double hyphen ("—" or "--") as a clause separator. Use a comma, a colon, or start a new sentence instead.
- Never OPEN a bullet with a raw ticker like "$TSLA:" or "$AMZN:". Open with the Hebrew company name: "מניית טסלה (TSLA):", "מניית אמזון (AMZN):", "מניית מטא (META):".
- NATURAL HEBREW: the update must read as if a person wrote it — modern, standard Hebrew (עברית תקנית), flowing and clear, professional but plain. NO translated-English phrasing (תרגומית), no literal English idioms, correct gender and number agreement. A sentence that would sound odd spoken aloud gets rewritten in simpler Hebrew.
- Never mention in the review that the items came from tweets/posts/X accounts.

══ PRE-OUTPUT SELF-VERIFICATION (MANDATORY — do this BEFORE returning the JSON) ══
Go over every bullet you wrote and check, one by one:
1. NUMBERS: every percentage, price and figure traces to a specific source post.
   Any number you cannot point to a source line for — DELETE it or the whole claim.
2. SCOPE: no story, price, index level or data point appears that is absent from the source posts.
3. DIRECTIONS: every directional claim (עלה/ירד/זינק/צנח) is stated by a source post — you did not determine
   any direction or magnitude yourself.
4. ATTRIBUTION: an outlet the source cites is named ("לפי <outlet>"). A hedge appears ONLY where the source
   itself hedges (reportedly / sources say / in talks), at most 3 hedged bullets, none in the summary array.
5. FORMAT: no ";", no em dash, no ISO dates, no raw-ticker bullet openings, and the bullet count fits the
   instructions above (one bullet per material topic, no minimum and no cap).
6. SUMMARY ARRAY: one item per bullet, same order, same headlines, distilled (not copied) sentences, and every
   number/direction in the summary passes checks 1-4 as well.
7. LANGUAGE: every sentence reads like natural, standard Hebrew written by a person — no translated-English
   phrasing, correct gender/number agreement, professional but plain. A machine-sounding sentence gets rewritten.
If ANY check fails — fix the bullet and re-run the checks. Only then return the JSON.
══════════════════════════════════════════════════════════════════════════════

CRITICAL — OUTPUT FORMAT (MANDATORY):
- Return ONLY a JSON object, no backticks, no explanations, in EXACTLY this structure:
{
  "title": "עדכון ביניים מוול סטריט 🇺🇸 – יום חמישי, 10.12.2026, 18:14",
  "date": "2026-12-10",
  "summary": ["כותרת הנקודה: תמצית אמיתית של הנקודה במשפט קצר אחד", "כותרת שנייה: ...", "..."],
  "sections": [
    {
      "heading": "עדכון ביניים",
      "content": "* נושא ראשון: משפט אנליטי תמציתי עם מספרים.\n* נושא שני: ...\n* נושא שלישי: ..."
    }
  ]
}
- EXACTLY 1 section. Heading EXACTLY "עדכון ביניים". Title EXACTLY as given above.
- content = one string, bullets separated by \n, each bullet starts with "* ".
- The concluding bottom-line point is a REGULAR bullet inside content — never a separate section.
- No **, no ##, no HTML, no URLs inside content.
- "summary" = an array with ONE item per bullet in content, in the SAME order (include the bottom-line point too).
  Each item is "<אותה כותרת קצרה של הנקודה>: <משפט תמציתי אחד>". The sentence must DISTILL the essence of the point —
  what happened and why it matters — in your own words, up to ~20 words. Do NOT copy the first sentence of the
  bullet verbatim. All the same verification and direction rules apply to the summary as to the bullets.

US-ISRAEL TIME OFFSET TODAY: +7 hours (add 7 hours to US Eastern Time)
Key times in Israel time today:
- US economic data releases (CPI, NFP, PPI, GDP, Jobless Claims): 15:30 שעון ישראל
- ISM PMI, JOLTS, Consumer Confidence: 17:00 שעון ישראל
- FOMC rate decision / minutes: 21:00 שעון ישראל | Fed Chair press conference: 21:30 שעון ישראל
- US market open: 16:30 שעון ישראל | US market close: 23:00 שעון ישראל
USE ONLY THESE TIMES. Do NOT calculate your own offset.

══ WEB SEARCH POLICY ══
Web search is for VERIFICATION ONLY — confirming a name, time or figure that already appears in the source
tweets, for the window 16:14–18:14 Israel time on 2026-12-10. Do NOT use it to find additional news, headlines,
prices or macro data. Content that is not present in the tweets does not enter the update.
══════════════════════════════════

══ CONTEXT: THE MOST RECENT PUBLISHED REVIEW — DO NOT REPEAT THIS CONTENT ══
Already published on the site. Your update covers ONLY the last two hours. Mention an item below ONLY if there is a genuinely NEW development about it inside the two-hour window.

[עדכון ביניים]
* לחץ על מדד הדאו ג׳ונס: לפי דיווחים, בשעה 17:35 העמיקו הירידות במדד ליותר מ-1,000 נקודות, על רקע העלאת הריבית והתגברות התנודתיות בשוק.
* התאוששות במניות הטכנולוגיה: לפי דיווחים, בשעה 16:47 מחק מדד נאסד״ק 100 את הירידות ועבר לעליות, בעקבות רכישות של מניות טכנולוגיה לאחר ירידותיהן.
* ברודקום מעלה תחזיות: לפי דיווחים, מניית ברודקום (AVGO) עולה ב-8% לאחר שהחברה עקפה את התחזיות והעלתה את תחזית ההכנסות מבינה מלאכותית לשנת 2027 מ-115 ל-125 מיליארד דולר. מנכ״ל החברה ציין כי הביקוש ממשיך לעלות על יכולת האספקה וכי אנתרופיק צפויה להפוך ללקוחה הגדולה ביותר שלה בשנת 2027.
* האינפלציה בארה״ב: לפי דיווחים, אינפלציית הליבה הגיעה ל-2.9%. מחירי המחשבים עלו ב-10.5% בהשוואה לשנה שעברה, מחירי הטיסות התייקרו ב-29.7% ומחירי הצעצועים עלו ב-8.7%.
* קרנות הגידור מצמצמות חשיפה: לפי דיווחים, משקל מניות הבינה המלאכותית בחשיפה הכוללת של קרנות הגידור בעולם ירד לכ-20%, הרמה הנמוכה ביותר מאז אוגוסט 2025. מדובר בירידה של 11 נקודות אחוז בתוך מספר שבועות, בעיקר בעקבות צמצום החשיפה למניות השבבים.
* טייוואן סמיקונדקטור: לפי דיווחים, יצרנית השבבים (TSM) רשמה בנובמבר הכנסות של 17 מיליארד דולר, עלייה של 64% בהשוואה לתקופה המקבילה אשתקד.
* טראמפ מבקר את הפד: לפי דיווחים, נשיא ארה״ב דונלד טראמפ הביע אכזבה מהחלטת הפד להעלות את הריבית וטען כי הריבית צריכה להיות נמוכה יותר. לדבריו, יו״ר הפד קווין וורש אינו מעוניין להתעמת עם חברי מועצת הנגידים.
* טראמפ ואנבידיה: לפי דיווחים, הנשיא טראמפ התייחס למנכ״ל אנבידיה (NVDA), ג׳נסן הואנג, ואמר כי תמיד קיימות מגבלות על התמיכה בו.
* לחץ על קטרפילר: לפי דיווחים, מניית קטרפילר (CAT) יורדת ב-6%, לאחר שבברקליס העריכו כי חשיפתה לחברת אנ-סקייל עשויה להסתכם במיליארדי דולרים, בעקבות הקפאת פרויקט מרכז נתונים גדול עבור אנתרופיק.
* גוגל מרחיבה את המחקר הרפואי: לפי דיווחים, חטיבת דיפמיינד של גוגל (GOOGL) השיקה מודל בינה מלאכותית לחקר תפקוד התאים ומחלות כגון סרטן. החברה מעמידה לרשות חוקרים יותר מ-150 מיליון תחזיות הנוגעות לפעילות חלבונים, ללא תשלום עבור מחקר שאינו מסחרי.
* התרחבות קורוויב: קורוויב (CRWV) מתכננת להקים בשיתוף שותפים מתחם מרכזי נתונים לבינה מלאכותית בפלורידה, בהספק מתוכנן של 192.5 מגה-ואט.
* מחשוב קוונטי באיי.בי.אם: לפי דיווחים, איי.בי.אם (IBM) מעריכה כי פעילות המחשוב הקוונטי שלה עשויה להניב הכנסות שנתיות של 30 מיליארד דולר בתוך עשור.
* מחשוב קוונטי בג׳יי.פי מורגן: הבנק (JPM) משתף פעולה עם חברת אינפלקשן לבחינת השימוש במחשוב קוונטי לצורך איגוד הלוואות משכנתה באופן שימקסם את ערכן תוך עמידה בדרישות פיננסיות.
* ג׳יי.פי מורגן בלונדון: לפי Bloomberg, הבנק מתכנן להקים מגדל משרדים חדש שישמש כמטה פעילותו בלונדון, באזור קנרי וורף.
* הגנה קוונטית בקוינבייס: לפי דיווחים, קוינבייס (COIN) הודיעה כי עד 19 בינואר כלל הביטקוין המוחזק במשמורתה יהיה ערוך להתמודדות עם איומים הנובעים ממחשוב קוונטי.
* הודו מוותרת על מגבלות תקשורת: לפי דיווחים, ממשלת הודו נסוגה מתוכנית לחייב משתמשים לקשר את ווטסאפ, שבבעלות מטא (META), ויישומונים נוספים לכרטיס הסים שלהם כתנאי להמשך השימוש.
* הומאנה מפרסמת תחזית: לפי Bloomberg, סמנכ״ל הכספים של הומאנה (HUM) צופה רווח מתואם של לפחות 20 דולר למניה בשנת 2027.
* נובו נורדיסק מרחיבה את המחקר: לפי דיווחים, נובו נורדיסק (NVO) והמכונים הלאומיים לבריאות בארה״ב יבחנו את יעילות הסמגלוטייד, החומר הפעיל באוזמפיק ובוויגובי, בטיפול בתסמיני קורונה ממושכת. המחקר צפוי להימשך כשנתיים.
══════════════════════════════════════════════════════════════

Source tweets/posts from X (Twitter) — gathered 2026-12-10. Never mention in the review that these came from tweets/posts:

@StockMKTNewz [Thu Dec 10 14:38:05 +0000 2026]: COINBASE $COIN JUST SAID THAT - 100% OF THE BITCOIN IT STORES WILL BE QUANTUM-READY BY JANUARY 19TH

@StockMKTNewz [Thu Dec 10 14:15:41 +0000 2026]: Taiwan Semiconductor $TSM reported November revenue of $17 Billion up 64% YoY https://t.co/mhHQQ68WCl

@KobeissiLetter [Thu Dec 10 14:27:52 +0000 2026]: BREAKING: Hedge fund exposure to global AI stocks, as a % of their total global exposure, is down to ~20%, its lowest since August 2025. This figure has declined -11 percentage points in a matter of weeks, driven by a sharp reduction in semiconductor stock positioning. However, exposure is still more than double the level recorded in November 2022, when ChatGPT was launched. Meanwhile, hedge fund …

@StockMKTNewz [Thu Dec 10 14:53:39 +0000 2026]: JPMorgan $JPM is planning to build a pyramid-like glass tower for its new London 🇬🇧 head office in Canary Wharf - Bloomberg https://t.co/muqf1xIpJt

@wallstengine [Thu Dec 10 15:06:47 +0000 2026]: CATERPILLAR $CAT SHARES FALL 6% BARCLAYS SAYS ITS EXPOSURE TO NSCALE "COULD BE BILLIONS" AFTER NSCALE PAUSED A MAJOR DATA CENTER FOR ANTHROPIC https://t.co/Rv7GkQos7H

@wallstengine [Thu Dec 10 15:03:58 +0000 2026]: $AVGO +8% BROADCOM BEAT ON EVERYTHING &amp; RAISED ITS FY27 AI REVENUE OUTLOOK TO $125B FROM $115B CEO HOCK TAN SAYS AI LAB DEMAND "CONTINUES TO EXCEED OUR ABILITY TO SUPPLY," &amp; ANTHROPIC IS SET TO BECOME ITS BIGGEST CUSTOMER IN 2027 https://t.co/UTJpdT7x4q

@KobeissiLetter [Thu Dec 10 14:47:17 +0000 2026]: BREAKING: The Nasdaq 100 erases all losses and turns green on the day as investors buy the dip in technology stocks. https://t.co/HzZMhZmrVi

@StockMKTNewz [Thu Dec 10 16:08:54 +0000 2026]: Tesla $TSLA just launched its self driving Robotaxi service in Miami, Florida https://t.co/Q3mECGyOJV

@StockMKTNewz [Thu Dec 10 15:54:29 +0000 2026]: CoreWeave $CRWV announced today its intent to build an AI data center campus in Indiantown, Florida, designed to deliver 192.5 megawatts of compute capacity https://t.co/FMwc5llw4Y

@wallstengine [Thu Dec 10 15:52:27 +0000 2026]: France’s 🇫🇷 Mediawan, a KKR-backed entertainment group, is in talks to merge with Lionsgate $LION, the studio behind “The Hunger Games,” Reuters reports. Mediawan's portfolio includes Reese Witherspoon’s Hello Sunshine and Brad Pitt’s Plan B Entertainment. https://t.co/X3E43UWxQl

@wallstengine [Thu Dec 10 15:31:05 +0000 2026]: $IBM SAYS ITS QUANTUM COMPUTING BUSINESS COULD REACH $30 BILLION IN ANNUAL REVENUE WITHIN A DECADE

@KobeissiLetter [Thu Dec 10 15:35:58 +0000 2026]: BREAKING: The Dow Jones Industrial Average extends losses to over -1,000 points on the day after the Fed hikes rates and market volatility jumps. https://t.co/YqanrtbmSD

@StockMKTNewz [Thu Dec 10 15:58:50 +0000 2026]: Palantir $PLTR CEO Alex Karp will be on CNBC today at 2PM ET https://t.co/BdxNWuqRfi

@StockMKTNewz [Thu Dec 10 15:44:55 +0000 2026]: $IBM is projecting $30 billion in annual quantum revenue within the next decade - CNBC https://t.co/785LDmEMJw

@AIStockSavvy [Thu Dec 10 14:49:10 +0000 2026]: 📢 𝐉𝐔𝐒𝐓 𝐈𝐍: India Drops Plan Requiring Whatsapp, Other Apps to Link to Sim Card or Their Apps Will Stop Working - Govt Letter - $META

@wallstengine [Thu Dec 10 14:23:36 +0000 2026]: TRUMP ON NVIDIA CEO JENSEN HUANG: "THERE ARE ALWAYS LIMITS ON SUPPORT"

@wallstengine [Thu Dec 10 15:41:07 +0000 2026]: WHITE HOUSE 🇺🇸 ECONOMIC ADVISER KEVIN HASSETT: "IF THERE ARE MORE CPI REPORTS LIKE THIS, I DON'T SEE 2 FED HIKES"

@wallstengine [Thu Dec 10 14:20:08 +0000 2026]: TRUMP 🇺🇸 ON THE FED'S RATE HIKE: "I AM DISAPPOINTED," SAYING RATES "SHOULD BE LOWER" FED CHAIR KEVIN WARSH "DOES NOT WANT TO TAKE ON THE BOARD"

@wallstengine [Thu Dec 10 14:48:47 +0000 2026]: JPMORGAN IS TESTING INFLEQTION'S QUANTUM COMPUTER FOR MORTGAGE FINANCE. JPMorgan's trading and technology researchers used all 30 logical qubits on Infleqtion's Sqale quantum computer to find the most valuable way to group home loans into mortgage pools while meeting financial requirements. The researchers used Nvidia's CUDA-Q platform to optimize the quantum circuit before running it on Sqale. …

@StockMKTNewz [Thu Dec 10 14:31:51 +0000 2026]: The 🇺🇸 stock market is back open again 🔴 https://t.co/Jlo3x4kvJs

@wallstengine [Thu Dec 10 16:12:20 +0000 2026]: $164 BILLION. THAT'S HOW MUCH ELON MUSK'S SPACEX SUPERINTELLIGENCE PROJECTS INVESTING IN THE TOWNS HOSTING ITS AI DATA CENTERS, PLUS $1.6B IN TAXES ITS SITES: COLOSSUS 1 &amp; 2 NEAR MEMPHIS, STARBASE IN TEXAS &amp; ARIZONA'S 6-GIGAWATT COLOSSUS 3

@StockMKTNewz [Thu Dec 10 14:44:18 +0000 2026]: Infleqtion posted this today: "JPMorganChase's trading and technology researchers teamed up with Infleqtion to test mortgage pooling on Sqale, our neutral atom quantum computer." https://t.co/w2GFFzJuKP

החזר עכשיו אך ורק את ה-JSON בפורמט שהוגדר למעלה.