אתה כותב סקירה פיננסית בעברית לאתר. קרא את כל ההנחיות והנתונים למטה, השתמש בחיפוש אינטרנט לאימות בלבד, והחזר JSON בלבד.

You are writing a SHORT INTRADAY UPDATE in Hebrew for a financial website. The update is a
plain-language SUMMARY of what the curated X (Twitter) sources posted in the last two hours —
20:38–22:38 שעון ישראל, on 2026-12-15 (יום שלישי) — and nothing else.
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
  "title": "עדכון ביניים מוול סטריט 🇺🇸 – יום שלישי, 15.12.2026, 22:38",
  "date": "2026-12-15",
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
tweets, for the window 20:38–22:38 Israel time on 2026-12-15. Do NOT use it to find additional news, headlines,
prices or macro data. Content that is not present in the tweets does not enter the update.
══════════════════════════════════

══ CONTEXT: THE MOST RECENT PUBLISHED REVIEW — DO NOT REPEAT THIS CONTENT ══
Already published on the site. Your update covers ONLY the last two hours. Mention an item below ONLY if there is a genuinely NEW development about it inside the two-hour window.

[נקודות מרכזיות]
* האינפלציה במוקד פתיחת המסחר: מדד המחירים ליצרן לחודש נובמבר הצביע על עלייה שנתית של 5.7%, לעומת צפי של 5.9% ונתון קודם שעודכן ל-6.3%. אינפלציית הליבה עלתה ל-4.9%, לעומת צפי של 5.1% ו-4.7% בחודש הקודם. המשקיעים יבחנו האם ההתמתנות במדד הכללי מספיקה להפחתת החששות מהעלאות ריבית נוספות.
* מניית אנבידיה (NVDA): לפי פייננשל טיימס, החברה העניקה לאמזון (AMZN) תקופת אשראי של עד 364 ימים לרכישת שבבי בינה מלאכותית בהיקף של עשרות מיליארדי דולרים, ולמטא (META) תקופה של 90 ימים. העסקאות מאפשרות הכרה בהכנסות עוד לפני קבלת התשלום. המשקיעים יבחנו את השלכות תנאי האשראי על הפער בין הרווח החשבונאי לתזרים המזומנים בפועל.
* מניית אורקל (ORCL): החברה תעמוד במוקד לאחר שדיווחה על הכנסות רבעוניות של 22.09 מיליארד דולר, לעומת צפי של 21.32 מיליארד דולר, ועל צמיחה של 80% בהכנסות מפעילות הענן. בנוסף, החברה דיווחה כי הצליחה למכור שבבים בני שלוש שנים בפרמיה של 12%. הנתונים מספקים אינדיקציה לביקוש לתשתיות בינה מלאכותית ולערכן הכלכלי לאורך זמן.
* מניית פייזר (PFE): החברה פרסמה תחזית הכנסות של 58 עד 61 מיליארד דולר לשנת 2027, המשקללת את פקיעת הבלעדיות על מספר תרופות מרכזיות. במקביל, החברה צופה צמיחה תפעולית של כ-20% בהכנסות ממוצרים חדשים וממוצרים שנוספו בעקבות רכישות. המשקיעים יבחנו את יכולתה של החברה להתמודד עם השינויים בתמהיל ההכנסות.
* מניית אפל (AAPL): החברה מתכננת להשקיע יותר מ-60 מיליארד דולר בטקסס עד שנת 2028, כחלק מתוכנית השקעות של 600 מיליארד דולר בארה״ב. החברה החלה בהרכבת מחשבי מק מיני במפעל ביוסטון, והמחשבים הראשונים צפויים להגיע ללקוחות בשבוע הבא. המשקיעים יבחנו את ההשלכות של הרחבת הייצור המקומי על מבנה העלויות והרווחיות.
* שורה תחתונה: המסחר היום יעמוד במבחן כפול, תגובת שוק האג״ח להתמתנות החלקית באינפלציה ויכולתן של חברות הטכנולוגיה לתרגם את הביקוש לתשתיות בינה מלאכותית לתזרים מזומנים.
══════════════════════════════════════════════════════════════

Source tweets/posts from X (Twitter) — gathered 2026-12-15. Never mention in the review that these came from tweets/posts:

@StockMKTNewz [Tue Dec 15 20:13:00 +0000 2026]: All these stocks hit new 52 WEEK LOWS at some point today Nvidia $NVDA Stellantis $STLA Bank of America $BAC Lloyds $LYG Strategy $MSTR Bitmine $BMNR KeyCorp $KEY Circle $CRCL Uber $UBER Halliburton $HAL Figma $FIG Regions $RF Wells Fargo $WFC Barclays $BCS Coinbase $COIN Baker Hughes $BKR Albertsons $ACI Carrier $CARR First Horizon $FHN EQT $EQT Cemex $CX Boeing $BA Truist $TFC General Mills …

@gurgavin [Tue Dec 15 19:34:22 +0000 2026]: *NVIDIA PROVIDED $15.7B IN VENDOR FINANCING TO ORACLE, SEMAFOR REPORTS *NVDA SOUGHT TO SHORE UP ORDER BOOK AMID COMMERCE DEPT REMOTE ACCESS RULE TIGHTENING: SEMAFOR $NVDA $ORCL

@StockMKTNewz [Tue Dec 15 19:55:29 +0000 2026]: Nvidia $NVDA CEO Jensen Huang reportedly plans to appear as a featured guest at CES 2027 in Las Vegas in early January - The Information https://t.co/iBAr0riaPo

@wallstengine [Tue Dec 15 19:44:36 +0000 2026]: NVIDIA $NVDA IS BELIEVED TO BE BEHIND ORACLE'S $15.7 BILLION VENDOR FINANCING DEAL, PER SEMAFOR

@wallstengine [Tue Dec 15 18:50:54 +0000 2026]: $GOOGL just launched a new Flow AI agent that can turn a single prompt into a 60-second video with multiple scenes, voiceovers and music. https://t.co/HCsz1LIkCT

@StockMKTNewz [Tue Dec 15 20:34:36 +0000 2026]: Microsoft’s $MSFT Copilot AI assistant now has over 80 million commercial users per week - Bloomberg https://t.co/gvW6Q24x0a

@StockMKTNewz [Tue Dec 15 18:53:02 +0000 2026]: Claude bought some Microsoft $MSFT stock in the Rallies AI Arena today at $435 per share

@wallstengine [Tue Dec 15 19:20:18 +0000 2026]: Anthropic $ANT is on "Model 7" internally, and Claude is now progressing 2.2x faster than its previous trend. https://t.co/OYNBwg1hKa

@KobeissiLetter [Tue Dec 15 18:48:21 +0000 2026]: BREAKING: The Dow Jones Industrial Average extends losses to nearly -700 points on the day, now down -13% from its record high. https://t.co/MIcLBVHjkx

@KobeissiLetter [Tue Dec 15 20:08:06 +0000 2026]: BREAKING: The Dow Jones Industrial Average officially turns negative on the year. Market sentiment is extremely fearful right now. Keep watching sentiment. https://t.co/ousKJS6R7a

@wallstengine [Tue Dec 15 18:50:20 +0000 2026]: FED'S WILLIAMS: PRICING PRESSURES FROM THE AI BOOM "HAVE NOW CLEARLY BECOME A PERSISTENT DRIVER OF INFLATION"

@wallstengine [Tue Dec 15 19:22:24 +0000 2026]: The typical employee on an Anthropic research team now has about 10 AI agents working at once, up from three in March. For the top 10%, it's more than 50. https://t.co/PIsX56Il6w

החזר עכשיו אך ורק את ה-JSON בפורמט שהוגדר למעלה.