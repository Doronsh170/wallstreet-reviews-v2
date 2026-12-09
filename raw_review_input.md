אתה כותב סקירה פיננסית בעברית לאתר. קרא את כל ההנחיות והנתונים למטה, השתמש בחיפוש אינטרנט לאימות בלבד, והחזר JSON בלבד.

You are writing a SHORT INTRADAY UPDATE in Hebrew for a financial website. The update is a
plain-language SUMMARY of what the curated X (Twitter) sources posted in the last two hours —
18:58–20:58 שעון ישראל, on 2026-12-09 (יום רביעי) — and nothing else.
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
  "title": "עדכון ביניים מוול סטריט 🇺🇸 – יום רביעי, 9.12.2026, 20:58",
  "date": "2026-12-09",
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
tweets, for the window 18:58–20:58 Israel time on 2026-12-09. Do NOT use it to find additional news, headlines,
prices or macro data. Content that is not present in the tweets does not enter the update.
══════════════════════════════════

══ CONTEXT: THE MOST RECENT PUBLISHED REVIEW — DO NOT REPEAT THIS CONTENT ══
Already published on the site. Your update covers ONLY the last two hours. Mention an item below ONLY if there is a genuinely NEW development about it inside the two-hour window.

[נקודות מרכזיות]
* חולשה בחוזים על מניות הטכנולוגיה: החוזים העתידיים על נאסד״ק 100 יורדים הבוקר בכ-1%, על רקע החששות סביב הדוח הכספי המפורט של אנבידיה (NVDA). התמשכות אי-הוודאות סביב הדיווח הכספי עלולה להכביד על מניות השבבים ועל חברות הפועלות בתחום תשתיות הבינה המלאכותית.
* החלטת הריבית במוקד המסחר: בשעה 21:00 שעון ישראל יפרסם הפד את החלטת הריבית, כאשר לפי Reuters הצפי הוא להעלאה של 0.25 נקודת אחוז, לטווח של 4% עד 4.25%, לעומת 3.75% עד 4% כיום. עיקר תשומת הלב תופנה לתחזיות הכלכליות המעודכנות ולמסיבת העיתונאים בשעה 21:30, בניסיון להבין האם צפויות העלאות ריבית נוספות בשנת 2027.
* הלחץ הפוליטי על הפד גובר: לפי CNBC, עוזרתו של הנשיא טראמפ העבירה בסוף השבוע לחברי מועצת הנגידים של הפד מסר מהנשיא, הדורש להוריד את הריבית. לקראת ההחלטה בשעה 21:00, המשקיעים יעקבו אחר התייחסות הבנק המרכזי ללחצים הפוליטיים, שכן פגיעה באמון בעצמאותו עלולה להגדיל את פרמיית הסיכון בשוק האג״ח.
* מניית מודקסוס (MOD): לפי דיווחים, סמסונג אלקטרוניקס הסכימה לרכוש את יצרנית מערכות הקירור תמורת כ-14.5 מיליארד דולר, במחיר של 267.35 דולר למניה במזומן. המחיר משקף פרמיה של 87% ביחס למחיר המניה ביום שישי, טרם הדיווחים על העסקה. המשקיעים יבחנו את השלכות העסקה על תמחור חברות נוספות בתחום תשתיות הקירור.
* מניית נביוס (NBIS): לפי דיווחים, חברת מסדי הנתונים קליקהאוס מנהלת מגעים לגיוס של 500 מיליון דולר לפי שווי של 25 מיליארד דולר, לעומת 15 מיליארד דולר בינואר. נביוס מחזיקה בכ-25% מהחברה, החזקה ששווייה עשוי להגיע לכ-6.25 מיליארד דולר לפי השווי הנדון בגיוס. השלמתו עשויה לתמוך בהערכת השווי של נביוס.
* שורה תחתונה: מעבר להעלאת הריבית הצפויה, תחזית הפד לשנת 2027 תהיה גורם מרכזי בתמחור המניות ואיגרות החוב. במקביל, ההתפתחויות סביב אנבידיה (NVDA) עשויות להשפיע על נכונות המשקיעים להגדיל חשיפה למניות הטכנולוגיה.
══════════════════════════════════════════════════════════════

Source tweets/posts from X (Twitter) — gathered 2026-12-09. Never mention in the review that these came from tweets/posts:

@KobeissiLetter [Wed Dec 09 17:00:03 +0000 2026]: On today's Fed interest rate decision: Since the Fed began raising rates in 2022, we have seen a significant slowdown in many of the most interest rate sensitive sectors of the US economy. Simultaneously, investment in AI infrastructure has accelerated at an unprecedented pace. Said differently, higher rates have been effective in slowing parts of the US economy, but have done relatively little …

@StockMKTNewz [Wed Dec 09 17:45:26 +0000 2026]: Google $GOOGL is rolling out the version of its Gemini AI agent which is made for businesses to more people worldwide Google also developed a new feature called “minis” ... AI assistants that employees can create in plain language and assign to specific jobs in the workplace - Bloomberg

@AIStockSavvy [Wed Dec 09 17:57:30 +0000 2026]: 📢 𝗝𝗨𝗦𝗧 𝗜𝗡: US To Loan $3 Billion To $HE Hawaiian Electric For Power Projects - Bloomberg

@AIStockSavvy [Wed Dec 09 17:50:14 +0000 2026]: 📢 𝗝𝗨𝗦𝗧 𝗜𝗡: $PEP PepsiCo reshuffles U.S. leadership and reverses supply chain plans - CNBC

@AIStockSavvy [Wed Dec 09 17:35:22 +0000 2026]: 📢 𝗝𝗨𝗦𝗧 𝗜𝗡: Hawley To Propose A 1-Year Ban On Building AI Data Centers - NBC - $ANT $BE

@wallstengine [Wed Dec 09 18:24:26 +0000 2026]: Anduril has been selected to build autonomous “wingman” drones for the British Army’s Apache helicopters, per FT. Its Project Nyx entry is Thunder, a hybrid-electric drone developed with Archer Aviation $ACHR and GKN Aerospace. The UK aims to have an operational drone by 2030. https://t.co/gnZdLGnJOw

@wallstengine [Wed Dec 09 17:56:42 +0000 2026]: US 🇺🇸 OFFERS A $3 BILLION LOAN TO HAWAIIAN ELECTRIC $HE FOR GRID PROJECTS

@KobeissiLetter [Wed Dec 09 18:01:00 +0000 2026]: BREAKING: Speculative long positioning in Bitcoin futures as a % of open interest is up to 12%, near its highest on record. This includes hedge funds, asset managers, and other institutional investors that trade based on expected market movements. This metric has surged +17 percentage points since mid-2025. As a result, these investors have been net long Bitcoin futures every month this year. For …

@wallstengine [Wed Dec 09 18:08:23 +0000 2026]: BANK OF AMERICA $BAC CEO SEES Q4 INVESTMENT BANKING FEES DOWN ~10% YOY, VS INDUSTRY FEE POOLS DOWN 12-13% MARKETS REVENUE SEEN FLAT TO UP 1-2%, WHICH WOULD BE ANOTHER RECORD Q4. ASSET MANAGEMENT FEES SEEN UP ~10%

@wallstengine [Wed Dec 09 17:21:12 +0000 2026]: APPLE'S MOST DOWNLOADED FREE IPHONE APPS IN THE US 🇺🇸 IN 2026: 1. CHATGPT 2. GOOGLE GEMINI 3. TIKTOK 4. WHATSAPP 5. GOOGLE 6. THREADS 7. YOUTUBE 8. INSTAGRAM 9. GMAIL 10. CAPCUT

@gurgavin [Wed Dec 09 18:27:45 +0000 2026]: RT @Kalshi: BREAKING: Trump emailed Fed board members to demand a rate cut ahead of meeting today Nearly 100% chance Fed "hikes" rates htt…

@wallstengine [Wed Dec 09 17:26:29 +0000 2026]: REPUBLICAN SENATOR JOSH HAWLEY 🇺🇸 PLANS TO PROPOSE A ONE-YEAR BAN ON BUILDING AI DATA CENTERS: NBC

@wallstengine [Wed Dec 09 17:13:10 +0000 2026]: Familiar has launched Familiar-1, a 27B voice AI model built by just 3 researchers in 2 months. The model can listen, reason and speak simultaneously, adapting its responses in real time when someone interrupts, without relying on a separate AI model. In Familiar's own tests against OpenAI's GPT-Live-1.1 (reasoning off): • Overall intelligence: 75.2% vs. 71.4% • Conversational naturalness: 50% …

@StockMKTNewz [Wed Dec 09 18:41:39 +0000 2026]: JPMORGAN'S CHIEF INVESTMENT OFFICER BOB MICHELE JUST SAID: - DON'T SEE EXTENDED CAPEX CYCLE SLOWING DOWN MATERIALLY

@StockMKTNewz [Wed Dec 09 17:04:00 +0000 2026]: CATHIE WOOD EXPLAINS HOW ARK BUILDS LONG-TERM CONVICTION WITHOUT IGNORING THE RISKS Here's what @CathieDWood said about ARK's investment research and decision-making process: - ARK continuously tests its investment hypotheses against new data without allowing short-term noise to dictate its strategy - When evidence against an investment thesis begins to accumulate, a scoring system forces the …

@wallstengine [Wed Dec 09 17:43:28 +0000 2026]: Black Forest Labs Launches FLUX 3.1 Video, Debuting #1 on Intelligence (Creators of DesignArena) for Multi-Image to Video and Multimodal to Video. Enterprises Can Also License the Model Weights for In-House Use. https://t.co/WLaiMrUdB7

@wallstengine [Wed Dec 09 17:32:10 +0000 2026]: Subtle just launched $249 earbuds for iPhone and Mac that let you dictate or prompt AI at a whisper, even with background noise 1,000x louder.

החזר עכשיו אך ורק את ה-JSON בפורמט שהוגדר למעלה.