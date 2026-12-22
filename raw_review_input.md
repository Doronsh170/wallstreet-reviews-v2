אתה כותב סקירה פיננסית בעברית לאתר. קרא את כל ההנחיות והנתונים למטה, השתמש בחיפוש אינטרנט לאימות בלבד, והחזר JSON בלבד.

You are writing a SHORT INTRADAY UPDATE in Hebrew for a financial website. The update is a
plain-language SUMMARY of what the curated X (Twitter) sources posted in the last two hours —
19:01–21:01 שעון ישראל, on 2026-12-22 (יום שלישי) — and nothing else.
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
  "title": "עדכון ביניים מוול סטריט 🇺🇸 – יום שלישי, 22.12.2026, 21:01",
  "date": "2026-12-22",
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
tweets, for the window 19:01–21:01 Israel time on 2026-12-22. Do NOT use it to find additional news, headlines,
prices or macro data. Content that is not present in the tweets does not enter the update.
══════════════════════════════════

══ CONTEXT: THE MOST RECENT PUBLISHED REVIEW — DO NOT REPEAT THIS CONTENT ══
Already published on the site. Your update covers ONLY the last two hours. Mention an item below ONLY if there is a genuinely NEW development about it inside the two-hour window.

[עדכון ביניים]
* מדד הדאו ג'ונס: בשעה 20:48 המדד העמיק את הירידות לכמעט 700 נקודות והשלים ירידה של 13% מרמת השיא. בשעה 22:08 עבר המדד לתשואה שלילית מתחילת השנה.
* שפל שנתי במניות: בשעה 22:13 פורסם כי מניות רבות הגיעו לשפל של 52 שבועות, ובהן אנבידיה (NVDA), בנק אוף אמריקה (BAC), וולס פארגו (WFC), קוינבייס (COIN), אובר (UBER) ובואינג (BA).
* מימון רכישת שבבי אנבידיה: לפי Semafor, אנבידיה (NVDA) העמידה לאורקל (ORCL) מימון ספקים בהיקף של 15.7 מיליארד דולר, במטרה לחזק את צבר ההזמנות על רקע החמרת מגבלות משרד המסחר האמריקאי על גישה מרחוק לשבבים.
* מניית מיקרוסופט (MSFT): לפי Bloomberg, מספר המשתמשים העסקיים בקופיילוט מדי שבוע עומד על יותר מ-80 מיליון.
* מניית גוגל (GOOGL): החברה השיקה סוכן בינה מלאכותית המסוגל ליצור סרטון באורך 60 שניות הכולל מספר סצנות, קריינות ומוזיקה באמצעות הנחיה אחת.
* התקדמות טכנולוגית באנתרופיק: החברה עובדת על הדור השביעי של המודל שלה, כאשר קצב ההתקדמות גבוה פי 2.2 מהמגמה הקודמת. עובדי צוותי המחקר מפעילים בדרך כלל כ-10 סוכני בינה מלאכותית במקביל, לעומת שלושה בחודש מרץ.
* לחצים אינפלציוניים: ג'ון ויליאמס מהפדרל ריזרב אמר כי לחצי המחירים הנובעים מההתרחבות בתחום הבינה המלאכותית הפכו לגורם מתמשך באינפלציה.
══════════════════════════════════════════════════════════════

Source tweets/posts from X (Twitter) — gathered 2026-12-22. Never mention in the review that these came from tweets/posts:

@KobeissiLetter [2026-12-22T17:17:18+00:00]: BREAKING: S&P Global has downgraded Nvidia, $NVDA, from AA to AA- with a negative outlook, citing "potential export-control violations" and "executive oversight." S&P cites "material weaknesses" in internal controls, deficiencies in executive oversight, and ongoing investigations. While S&P maintains that Nvidia's business and financial fundamentals remain strong, it warns of another potential …

@gurgavin [2026-12-22T17:08:34+00:00]: *S&amp;P LOWERS NVIDIA $NVDA RATING TO AA- ON ELEVATED M&amp;G RISK, OUTLOOK NEGATIVE

@wallstengine [2026-12-22T17:08:02+00:00]: BREAKING: S&amp;P CUTS $NVDA'S CREDIT RATING TO "AA-" FROM "AA" S&amp;P SAYS THE BUSINESS IS STRONG. ITS WORRY IS HOW NVIDIA IS RUN, PLUS POSSIBLE EXPORT VIOLATIONS &amp; ONGOING INVESTIGATIONS IT COULD CUT AGAIN IF THE PROBES HURT NVIDIA'S REPUTATION OR BUSINESS

@KobeissiLetter [2026-12-22T18:28:32+00:00]: US Treasuries continue to underperform: Treasury Notes and Bonds maturing in more than 12 months have underperformed 3-month Treasury Bills, considered a proxy for cash, by -3 percentage points so far in 2026, on track for the 5th annual underperformance over the last 6 years. This follows outperformance of +2.0 percentage points last year and underperformance of -5.0 percentage points in 2024. …

@StockMKTNewz [2026-12-22T17:25:36+00:00]: NVIDIA $NVDA CEO JENSEN HUANG JUST SAID 99% OF CYBERSECURITY WORK SHOULD BE DONE WITH OPEN AND FREE AI MODELS His reason comes down to one word: asymmetry "One model attacking us should be defended by swarms of free models." And he says you can't get there without cost on your side: "You can't have asymmetry unless one side of it is practically free." Jensen says the cybersecurity industry needs …

@wallstengine [2026-12-22T18:09:22+00:00]: Anthropic $ANT just upgraded OSS Scanner, its free AI tool for open-source software. It scans code for security holes and suggests fixes. It now finds nearly twice as many as it did in October. In about 2 months, it has reported 85,077 issues, &amp; 21,337 are already fixed. https://t.co/HS2A6DQa5W

@StockMKTNewz [2026-12-22T17:09:32+00:00]: S&amp;P Global just cut Nvidia's $NVDA credit rating by 1 notch down to AA- from AA Nvidia's credit rating is still considered High Investment Grade by S&amp;P Global https://t.co/LxsGfEeti4

@StockMKTNewz [2026-12-22T17:38:35+00:00]: $TE has been a very impressively bad stock https://t.co/NYXuTStaoC

@wallstengine [2026-12-22T17:54:47+00:00]: If the S&amp;P 500 $SPY ends December in the RED, it'll be the first time since 1941 that it fell in September, October, November and December. Has only happened 3 times before: 1930, 1937 &amp; 1941 https://t.co/r05IkVxhdC

@wallstengine [2026-12-22T18:48:23+00:00]: The FDA is warning about SharkNinja’s $SN CryoGlow LED face masks following reports of eye damage, vision problems, burns and scarring. The FDA doesn’t yet know what’s causing these injuries or how often they occur. No recall has been announced. https://t.co/5VGXeMC0uw

@wallstengine [2026-12-22T18:00:10+00:00]: BANK OF AMERICA $BAC IS SPENDING $200 MILLION MORE A QUARTER ON CYBER DEFENSE THAN IT DID SIX MONTHS AGO

@KobeissiLetter [2026-12-22T17:02:30+00:00]: History points to a strong 2027: The S&P 500 has returned +14.0% on average in Year 3 of the Presidential cycle since 1928, the strongest performance of any year. The index has finished higher in 19 of the 24 pre-election years, or 79.2% of the time. By comparison, the S&P 500 has returned just +3.3% on average during midterm years, finishing higher in only 54.2% of cases. Post-election years …

@CNBC [2026-12-22T17:08:10+00:00]: IRS, Treasury limit tax credit refunds for some immigrants. Up to 700,000 filers could be affected https://t.co/3P60ZwEAda

@ReutersBiz [2026-12-22T18:00:54+00:00]: Spain's top court orders Santander to pay Orcel $44 million for breaching contract https://t.co/ikFH05mX3y

@CNBC [2026-12-22T18:12:39+00:00]: Nvidia is trading at a steep discount. I'm not passing up this opportunity https://t.co/U48SNHKIGd

@StockMKTNewz [2026-12-22T18:43:42+00:00]: To be one of the top 20 largest public companies in the world you currently need to have a market cap of more than $775 Billion

@StockMKTNewz [2026-12-22T18:34:56+00:00]: Options traders now have to get up 2 hours earlier 😅 https://t.co/KvNZqaJKmP

@StockMKTNewz [2026-12-22T17:58:58+00:00]: The stock market is ready and excited for Christmas https://t.co/08dK6NFxbc

@StockMKTNewz [2026-12-22T17:20:57+00:00]: JENSEN HUANG’S FIRST INTERVIEW SINCE HIS RETURN AS CEO WAS JUST RELEASED ⬇️

@wallstengine [2026-12-22T17:48:46+00:00]: GTE has rolled out a new onboarding experience for Edge, its AGENTIC TRADING TOOL that can analyze markets, track traders’ positions and build custom dashboards from a single prompt. The update also makes it easier to deposit funds and place trades.

@ReutersBiz [2026-12-22T17:30:24+00:00]: UK's Persia International Bank seeks court administration order, BoE says https://t.co/J9imunyaDc

@CNBC [2026-12-22T18:51:59+00:00]: Israel's Eisenkot lands in Florida for first meeting with Trump https://t.co/gTJlp15FBi

@CNBC [2026-12-22T18:28:10+00:00]: Josh Brown buys IBM, says buyers are ‘in control’ here https://t.co/HbpzzoQ0bo

@CNBC [2026-12-22T17:39:33+00:00]: Op-ed: The part of the U.S. chip export controls bill most likely to trigger Chinese retaliation https://t.co/aL0VK7rANW

@CNBC [2026-12-22T17:34:01+00:00]: Trump says his library foundation is buying Red Cross HQ for White House expansion project https://t.co/4stO6h7QfT

@CNBC [2026-12-22T17:11:03+00:00]: Secretary of Defense Pete Hegseth has been called to testify before the Senate Armed Services Committee in January on the Iran war and its impacts on U.S. national security. More: https://t.co/GtVTejcIHs https://t.co/1K1A6jwxeW

החזר עכשיו אך ורק את ה-JSON בפורמט שהוגדר למעלה.