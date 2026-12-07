אתה כותב סקירה פיננסית בעברית לאתר. קרא את כל ההנחיות והנתונים למטה, השתמש בחיפוש אינטרנט לאימות בלבד, והחזר JSON בלבד.

You are writing a SHORT INTRADAY UPDATE in Hebrew for a financial website. The update is a
plain-language SUMMARY of what the curated X (Twitter) sources posted in the last two hours —
18:03–20:03 שעון ישראל, on 2026-12-07 (יום שני) — and nothing else.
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
  "title": "עדכון ביניים מוול סטריט 🇺🇸 – יום שני, 7.12.2026, 20:03",
  "date": "2026-12-07",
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
tweets, for the window 18:03–20:03 Israel time on 2026-12-07. Do NOT use it to find additional news, headlines,
prices or macro data. Content that is not present in the tweets does not enter the update.
══════════════════════════════════

══ CONTEXT: THE MOST RECENT PUBLISHED REVIEW — DO NOT REPEAT THIS CONTENT ══
Already published on the site. Your update covers ONLY the last two hours. Mention an item below ONLY if there is a genuinely NEW development about it inside the two-hour window.

[נקודות מרכזיות]
* החוזים העתידיים תחת לחץ: לפי Benzinga, החוזים על הנאסד״ק 100 יורדים הבוקר בכ-1.78%, החוזים על S&P 500 בכ-0.92% והחוזים על הדאו ג׳ונס בכ-0.41%. הירידות החדות בחוזים על מניות הטכנולוגיה משקפות את החשש הגובר בנוגע לקצב הצמיחה בענף הבינה המלאכותית, לצד דריכות המשקיעים לקראת פרסום דוח התעסוקה.
* דוח התעסוקה במוקד: בשעה 15:30 שעון ישראל יפורסם דוח התעסוקה לחודש נובמבר, עם צפי לתוספת של 90 אלף משרות לעומת 165 אלף באוקטובר, ושיעור אבטלה שצפוי להישאר ברמה של 4.1%. לפי דיווחים, הנשיא טראמפ אמר כי יו״ר הפד, קווין וורש, מעריך שהנתונים יהיו חזקים. הפתעה כלפי מעלה עשויה להעלות את תשואות האג״ח ולהכביד על מניות הצמיחה.
* הצמיחה של OpenAI מתמתנת: לפי WSJ, קצב ההכנסות השנתי של החברה נותר בנובמבר ברמה של כ-50 מיליארד דולר, כמעט 20% מתחת ליעד שהציבה לרבעון הרביעי. המשקיעים יבחנו את השלכות ההאטה על הביקושים לתשתיות מחשוב ועל יכולתן של ספקיות דוגמת אנבידיה (NVDA) וקורוויב (CRWV) להצדיק את ציפיות הצמיחה הגבוהות.
* מניית טסלה (TSLA): לפי CNBC, טסלה וספייס אקס (SPCX) פועלות לגיבוש תנאי מיזוג אפשרי עוד לפני חג המולד, בעסקה שעשויה ליצור חברה בשווי של יותר מ-3.5 טריליון דולר. ככל שיתפרסמו פרטים נוספים, המשקיעים יבחנו את מבנה העסקה, יחס החלפת המניות והערך הכלכלי שהיא עשויה לייצר לבעלי המניות הקיימים.
* מניית ג׳י.אי ורנובה (GEV): לפי Reuters, מנכ״ל החברה מעריך כי צבר ההזמנות יגיע לפחות ל-250 מיליארד דולר ב-2027. התחזית מדגישה את פוטנציאל הצמיחה בתחום תשתיות האנרגיה, בין היתר על רקע צורכי החשמל של מרכזי הנתונים. המשקיעים יתמקדו ביכולת החברה לתרגם את צבר ההזמנות להכנסות ולשיפור ברווחיות.
* שורה תחתונה: לקראת החלטת הריבית של הפד ביום רביעי, 9.12, נתוני התעסוקה עשויים להשפיע באופן משמעותי על תמחור תוואי הריבית. במקביל, המשקיעים יבחנו אם החששות בנוגע לקצב החזר ההשקעות בענף הבינה המלאכותית ימשיכו להכביד על מניות הטכנולוגיה לאחר פתיחת המסחר.
══════════════════════════════════════════════════════════════

Source tweets/posts from X (Twitter) — gathered 2026-12-07. Never mention in the review that these came from tweets/posts:

@StockMKTNewz [Mon Dec 07 16:29:17 +0000 2026]: NINJATRADER JUST LAUNCHED SINGLE-STOCK PERPETUAL FUTURES ON 10 OF THE BIGGEST US STOCKS The 10 stocks at launch: • Tesla $TSLA • Nvidia $NVDA • Apple $AAPL • Amazon $AMZN • Microsoft $MSFT • Alphabet $GOOGL • Broadcom $AVGO • Micron $MU • Palantir $PLTR • SpaceX What it means in English: • No expiration dates or contract rolls, so you can hold as long as you want • Regular funding payments keep …

@KobeissiLetter [Mon Dec 07 17:27:49 +0000 2026]: BREAKING: Nvidia, $NVDA, has hired executive recruitment firm Russell Reynolds Associates to search for its first-ever Chief Compliance Officer, per Bloomberg. The new executive will report directly to both Jensen Huang and Nvidia’s board. Nvidia is also recruiting a Chief Security Officer and a VP of Global Intelligence and National Security.

@AIStockSavvy [Mon Dec 07 16:32:27 +0000 2026]: 📢 𝗝𝗨𝗦𝗧 𝗜𝗡: NVIDIA, OpenAI and Microsoft team up to build more useful AI agents. - $NVDA $MSFT

@StockMKTNewz [Mon Dec 07 17:57:46 +0000 2026]: Eli Lilly $LLY just announced a new $30 Billion share buyback program on top of its existing $6B program Eli Lilly also raised its quarterly dividend up 15% to $1.99 per share https://t.co/WkrPUO3BK0

@wallstengine [Mon Dec 07 18:01:10 +0000 2026]: Eli Lilly has authorized a new $30 billion share buyback program and raised its quarterly dividend by 15% to $1.99 per share. The new buyback will begin once Lilly completes the remaining $6 billion under its existing $15 billion repurchase program. Year to date $LLY is up 33% https://t.co/EfNSU9JeAs

@wallstengine [Mon Dec 07 17:54:50 +0000 2026]: ELI LILLY $LLY AUTHORIZES A NEW $30 BILLION SHARE BUYBACK &amp; RAISES ITS QUARTERLY DIVIDEND BY 15% TO $1.99 PER SHARE.

@StockMKTNewz [Mon Dec 07 17:44:04 +0000 2026]: Mastercard $MA stock hit new 52 WEEK HIGHS today https://t.co/4GAZAUjsyK

@StockMKTNewz [Mon Dec 07 17:18:44 +0000 2026]: Disney $DIS stock hit new 52 WEEK HIGHS today https://t.co/Ta4jANCfOU

@AIStockSavvy [Mon Dec 07 18:02:15 +0000 2026]: 📢 𝗝𝗨𝗦𝗧 𝗜𝗡: Congressional Democrats Ramp Up Scrutiny of Elon Musk and Data Centers - WSJ - $SPCX

@AIStockSavvy [Mon Dec 07 17:26:24 +0000 2026]: 📢 𝗝𝗨𝗦𝗧 𝗜𝗡: $APLD Applied Digital Announces Proposed Offering of $1.49 Billion of Senior Secured Notes to Fund a data center at Delta Forge 1 https://t.co/cIT4lJCSII

@wallstengine [Mon Dec 07 16:49:15 +0000 2026]: NVIDIA, MICROSOFT &amp; OPENAI ARE FORMING A CONSORTIUM SO AI AGENTS FROM DIFFERENT COMPANIES CAN SHARE DATA &amp; CONTEXT. https://t.co/2iDGNnfSrV

@KobeissiLetter [Mon Dec 07 16:34:00 +0000 2026]: BREAKING: Global equity funds attracted +$17.1 billion in inflows in the week ending December 2nd, following the previous week's -$22.8 billion outflow. European equity funds led demand, attracting +$11.7 billion, followed by Asian funds at +$1.8 billion, and US funds at +$690 million. Global equity sector funds recorded +$84.9 million in inflows, following -$12.9 billion in outflows in the prior …

@wallstengine [Mon Dec 07 17:27:00 +0000 2026]: Color has raised $12.5M led by NFX, with backing from a16z speedrun and Parable, and launched its @colorapp Proactive AI assistant to everyone today. Consumer AI needs to anticipate users’ needs and handle everyday tasks before being asked.

@StockMKTNewz [Mon Dec 07 17:36:34 +0000 2026]: This is what a Humanoid/Robotics event looks like in December 2026 My sponsors over at KraneShares currently have a in person pop up in New York City which you can attend This is what it looks like⬇️ Open to the public on the weekends and by appointment Monday through Thursday https://t.co/SngmymTavW

@wallstengine [Mon Dec 07 16:22:05 +0000 2026]: Infleqtion CTO Pranav Gokhale on WOLF, talking about the quantum threat to encryption 👇

@wallstengine [Mon Dec 07 17:08:56 +0000 2026]: RT @wallstengine: ELI LILLY'S NEXT OBESITY DRUG RETATRUTIDE JUST BEAT ZEPBOUND, ITS OWN TOP-SELLING DRUG Retatrutide vs Zepbound, 80-week…

החזר עכשיו אך ורק את ה-JSON בפורמט שהוגדר למעלה.