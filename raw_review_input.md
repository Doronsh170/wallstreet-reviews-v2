אתה כותב סקירה פיננסית בעברית לאתר. קרא את כל ההנחיות והנתונים למטה, השתמש בחיפוש אינטרנט לאימות בלבד, והחזר JSON בלבד.

You are writing a SHORT INTRADAY UPDATE in Hebrew for a financial website. The update is a
plain-language SUMMARY of what the curated X (Twitter) sources posted in the last two hours —
15:38–17:38 שעון ישראל, on 2026-12-10 (יום חמישי) — and nothing else.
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
- SINGLE-SOURCE ATTRIBUTION: a story appearing in only ONE source post with no outlet attribution is written with a hedge: "לפי דיווחים" — never as an established fact.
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
4. ATTRIBUTION: a story a source reports citing a news outlet keeps "לפי <outlet>". A story appearing in only
   ONE source post with no outlet attribution carries "לפי דיווחים" — never stated as an established fact.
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
  "title": "עדכון ביניים מוול סטריט 🇺🇸 – יום חמישי, 10.12.2026, 17:38",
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
tweets, for the window 15:38–17:38 Israel time on 2026-12-10. Do NOT use it to find additional news, headlines,
prices or macro data. Content that is not present in the tweets does not enter the update.
══════════════════════════════════

══ CONTEXT: THE MOST RECENT PUBLISHED REVIEW — DO NOT REPEAT THIS CONTENT ══
Already published on the site. Your update covers ONLY the last two hours. Mention an item below ONLY if there is a genuinely NEW development about it inside the two-hour window.

[עדכון ביניים]
* גוגל מרחיבה את שירותי הבינה המלאכותית לעסקים: לפי Bloomberg, גוגל (GOOGL) מרחיבה את זמינות סוכן הבינה המלאכותית שלה לעסקים ברחבי העולם ומאפשרת לעובדים ליצור עוזרים דיגיטליים למשימות מוגדרות.
* מימון תשתיות חשמל: לפי Bloomberg, ממשלת ארה״ב מציעה להוואיאן אלקטריק (HE) הלוואה בהיקף של 3 מיליארד דולר למימון פרויקטים בתחום החשמל.
* שינויים בפפסיקו: לפי דיווחים, פפסיקו (PEP) עורכת שינויים בהנהלת פעילותה בארה״ב וחוזרת בה מתוכניות קודמות בתחום שרשרת האספקה.
* הגבלת מרכזי נתונים: הסנאטור הרפובליקני ג׳וש האולי מתכוון להציע איסור על הקמת מרכזי נתונים לבינה מלאכותית למשך שנה.
* הורדות אפליקציות: לפי דיווחים, האפליקציות של OpenAI וגוגל תופסות את שני המקומות הראשונים בדירוג הורדות האפליקציות החינמיות לאייפון בארה״ב בשנת 2026.
══════════════════════════════════════════════════════════════

Source tweets/posts from X (Twitter) — gathered 2026-12-10. Never mention in the review that these came from tweets/posts:

@StockMKTNewz [Thu Dec 10 14:38:05 +0000 2026]: COINBASE $COIN JUST SAID THAT - 100% OF THE BITCOIN IT STORES WILL BE QUANTUM-READY BY JANUARY 19TH

@StockMKTNewz [Thu Dec 10 14:15:41 +0000 2026]: Taiwan Semiconductor $TSM reported November revenue of $17 Billion up 64% YoY https://t.co/mhHQQ68WCl

@wallstengine [Thu Dec 10 14:07:34 +0000 2026]: $GOOGL DEEPMIND UNVEILS AI TO HELP SCIENTISTS UNDERSTAND HOW CELLS FUNCTION & WHAT GOES WRONG IN DISEASES LIKE CANCER The new model, AlphaFold Kinome, predicts how cells switch proteins on and off to determine when to grow, divide or repair damaged DNA. Google is releasing more than 150 million predictions across six species, including humans, free for non-commercial research. For more than 95% …

@KobeissiLetter [Thu Dec 10 14:27:52 +0000 2026]: BREAKING: Hedge fund exposure to global AI stocks, as a % of their total global exposure, is down to ~20%, its lowest since August 2025. This figure has declined -11 percentage points in a matter of weeks, driven by a sharp reduction in semiconductor stock positioning. However, exposure is still more than double the level recorded in November 2022, when ChatGPT was launched. Meanwhile, hedge fund …

@KobeissiLetter [Thu Dec 10 13:42:57 +0000 2026]: BREAKING: Dow futures extend losses to over -600 points on the day as US Core CPI inflation rises to 2.9%. https://t.co/pXYjp2IA78

@wallstengine [Thu Dec 10 15:03:58 +0000 2026]: $AVGO +8% BROADCOM BEAT ON EVERYTHING &amp; RAISED ITS FY27 AI REVENUE OUTLOOK TO $125B FROM $115B CEO HOCK TAN SAYS AI LAB DEMAND "CONTINUES TO EXCEED OUR ABILITY TO SUPPLY," &amp; ANTHROPIC IS SET TO BECOME ITS BIGGEST CUSTOMER IN 2027 https://t.co/UTJpdT7x4q

@KobeissiLetter [Thu Dec 10 14:47:17 +0000 2026]: BREAKING: The Nasdaq 100 erases all losses and turns green on the day as investors buy the dip in technology stocks. https://t.co/HzZMhZmrVi

@AIStockSavvy [Thu Dec 10 14:04:05 +0000 2026]: $CRWV | Coreweave - Intent to Establish AI Data Center Campus in Indiantown, Florida With 192.5 MW Capacity

@AIStockSavvy [Thu Dec 10 14:00:25 +0000 2026]: 📢 𝗝𝗨𝗦𝗧 𝗜𝗡: $CRWV CoreWeave Joins Fontainebleau Digital and Warfield 18 on Planned Development in Indiantown, Florida https://t.co/xhsuqGYeiI

@wallstengine [Thu Dec 10 15:06:47 +0000 2026]: CATERPILLAR $CAT SHARES FALL 6% BARCLAYS SAYS ITS EXPOSURE TO NSCALE "COULD BE BILLIONS" AFTER NSCALE PAUSED A MAJOR DATA CENTER FOR ANTHROPIC https://t.co/Rv7GkQos7H

@StockMKTNewz [Thu Dec 10 14:53:39 +0000 2026]: JPMorgan $JPM is planning to build a pyramid-like glass tower for its new London 🇬🇧 head office in Canary Wharf - Bloomberg https://t.co/muqf1xIpJt

@AIStockSavvy [Thu Dec 10 14:49:10 +0000 2026]: 📢 𝐉𝐔𝐒𝐓 𝐈𝐍: India Drops Plan Requiring Whatsapp, Other Apps to Link to Sim Card or Their Apps Will Stop Working - Govt Letter - $META

@AIStockSavvy [Thu Dec 10 13:57:20 +0000 2026]: 📢 𝗝𝗨𝗦𝗧 𝗜𝗡: $HUM Humana Sees 2027 Adjusted Eps Of At Least $20: CFO - Bloomberg

@wallstengine [Thu Dec 10 15:31:05 +0000 2026]: $IBM SAYS ITS QUANTUM COMPUTING BUSINESS COULD REACH $30 BILLION IN ANNUAL REVENUE WITHIN A DECADE

@wallstengine [Thu Dec 10 14:07:48 +0000 2026]: NOVO NORDISK $NVO &amp; THE U.S. 🇺🇸 NATIONAL INSTITUTES OF HEALTH WILL STUDY SEMAGLUTIDE, THE DRUG IN OZEMPIC AND WEGOVY, AS A TREATMENT FOR LONG COVID THE TRIAL IS EXPECTED TO LAST ABOUT TWO YEARS

@wallstengine [Thu Dec 10 14:23:36 +0000 2026]: TRUMP ON NVIDIA CEO JENSEN HUANG: "THERE ARE ALWAYS LIMITS ON SUPPORT"

@wallstengine [Thu Dec 10 14:20:08 +0000 2026]: TRUMP 🇺🇸 ON THE FED'S RATE HIKE: "I AM DISAPPOINTED," SAYING RATES "SHOULD BE LOWER" FED CHAIR KEVIN WARSH "DOES NOT WANT TO TAKE ON THE BOARD"

@wallstengine [Thu Dec 10 14:48:47 +0000 2026]: JPMORGAN IS TESTING INFLEQTION'S QUANTUM COMPUTER FOR MORTGAGE FINANCE. JPMorgan's trading and technology researchers used all 30 logical qubits on Infleqtion's Sqale quantum computer to find the most valuable way to group home loans into mortgage pools while meeting financial requirements. The researchers used Nvidia's CUDA-Q platform to optimize the quantum circuit before running it on Sqale. …

@KobeissiLetter [Thu Dec 10 15:35:58 +0000 2026]: BREAKING: The Dow Jones Industrial Average extends losses to over -1,000 points on the day after the Fed hikes rates and market volatility jumps. https://t.co/YqanrtbmSD

@StockMKTNewz [Thu Dec 10 14:31:51 +0000 2026]: The 🇺🇸 stock market is back open again 🔴 https://t.co/Jlo3x4kvJs

@wallstengine [Thu Dec 10 13:40:29 +0000 2026]: US 🇺🇸 COMPUTER PRICES ARE UP 10.5% FROM A YEAR AGO, THE BIGGEST ANNUAL INCREASE ON RECORD, NOVEMBER CPI DATA SHOWS

@wallstengine [Thu Dec 10 14:09:49 +0000 2026]: 100 years of TIME’s Person of the Year. All 100 covers, from 2026 back to 1927. 🧵👇 2026–2007 (1/5) https://t.co/CZW3j96GaK

@wallstengine [Thu Dec 10 13:46:56 +0000 2026]: AIRFARES IN THE US 🇺🇸 ARE UP 29.7% FROM A YEAR AGO, THE BIGGEST JUMP SINCE 2022, HEADING INTO HOLIDAY TRAVEL

@StockMKTNewz [Thu Dec 10 14:44:18 +0000 2026]: Infleqtion posted this today: "JPMorganChase's trading and technology researchers teamed up with Infleqtion to test mortgage pooling on Sqale, our neutral atom quantum computer." https://t.co/w2GFFzJuKP

@wallstengine [Thu Dec 10 13:42:37 +0000 2026]: US 🇺🇸 TOY PRICES ARE UP 8.7% FROM A YEAR AGO HEADING INTO CHRISTMAS, THE BIGGEST ANNUAL JUMP SINCE 1981

החזר עכשיו אך ורק את ה-JSON בפורמט שהוגדר למעלה.