"""Guards for the site's WhatsApp share link (index.html).

The shared message once embedded location.href — whatever URL the sharer was
viewing at that moment. Sharing from a temporary preview/proxy address sent
recipients to a blocked page. These tests lock in the fix: the share link must
always be the canonical public site URL, hardcoded as SITE_URL.
"""
import re
from pathlib import Path

INDEX_HTML = (Path(__file__).resolve().parent.parent / "index.html").read_text(encoding="utf-8")

CANONICAL_URL = "https://doronsh170.github.io/wallstreet-reviews-v2/"


def share_function_body():
    match = re.search(r"function shareWhatsApp\(\)\{.*?\n\}", INDEX_HTML, re.DOTALL)
    assert match, "shareWhatsApp() not found in index.html"
    return match.group(0)


def test_site_url_constant_is_canonical():
    match = re.search(r"const SITE_URL = '([^']+)'", INDEX_HTML)
    assert match, "SITE_URL constant not found in index.html"
    assert match.group(1) == CANONICAL_URL


def test_share_message_uses_site_url():
    """Run the actual share code with stubbed browser APIs, without sending."""
    import subprocess
    scripts = [re.search(pattern, INDEX_HTML, re.S).group(0) for pattern in (
        r"const SITE_URL = '[^']+';",
        r"const MODE_KEYS = \{.*?\n\};",
        r"const MAX_SHARE_URL_CHARS = \d+;",
        r"function reviewDeepLink\(.*?\n\}",
        r"async function shareWhatsApp\(\).*?\n\}",
    )]
    harness = r"""
const assert = require('node:assert/strict');
const currentReview = {title:'Review', date:'2026-12-18'};
const currentReviewKey = 'weeklySummary';
const stripCtl = s => s;
const summariesOf = () => [{text:'Summary'}];
const setTimeout = () => {};
let message, calls;
const navigator = {userAgent:'', clipboard:{writeText(s){calls.push('copy'); message=s;}}};
const document = {body:{appendChild(){}}, createElement(){return {
    style:{}, remove(){}, click(){
        calls.push('mobile');
        message = new URL(this.href).searchParams.get('text');
    }
}}};
(async () => {
    for (const route of ['native','mobile','copy']) {
        calls = [];
        message = undefined;
        navigator.userAgent = route === 'mobile' ? 'iPhone' : 'Desktop';
        navigator.share = async payload => {
            calls.push('native');
            if (route !== 'native') throw Error('unsupported');
            assert.equal(payload.title, currentReview.title);
            message = payload.text;
        };
        await shareWhatsApp();
        assert.deepEqual(calls, route === 'native' ? ['native'] : ['native',route]);
        assert.ok(message.includes(SITE_URL + '?review=weekly_summary&date=2026-12-18'));
        assert.ok(message.endsWith('\nhttps://doron-tools.com/'));
        assert.ok(!message.includes('doronsh170.github.io/doron-tools/'));
    }
})().catch(e => { console.error(e); process.exitCode = 1; });
"""
    subprocess.run(["node", "-"], input="\n".join(scripts + [harness]),
                   encoding="utf-8", check=True, timeout=15)


def test_share_message_never_uses_dynamic_location():
    body = share_function_body()
    for forbidden in ("location.href", "window.location", "document.URL", "document.location"):
        assert forbidden not in body, (
            f"shareWhatsApp() uses {forbidden}: the shared link must be the fixed "
            "SITE_URL, never the address the sharer happens to be viewing from"
        )


def test_share_button_is_wired():
    assert 'onclick="shareWhatsApp()"' in INDEX_HTML, "the share button lost its onclick handler"


def test_share_uses_navigator_share_first():
    # Both links are already embedded in text. A separate URL can duplicate them.
    body = share_function_body()
    assert re.search(r"await navigator\.share\(\{ title:.*text: message \}\)", body)
    code = "\n".join(l for l in body.split("\n") if not l.strip().startswith("//"))
    assert "window.open" not in code


def test_share_never_navigates_to_whatsapp_domains():
    # Filtered networks block every whatsapp.com HTTP endpoint with
    # ERR_BLOCKED_BY_RESPONSE — wa.me, api.whatsapp.com and web.whatsapp.com
    # may never appear as navigation URLs. The whatsapp:// app scheme is a
    # MOBILE-ONLY fallback and must sit behind the isMobile guard.
    body = share_function_body()
    code = "\n".join(l for l in body.split("\n") if not l.strip().startswith("//"))
    assert "wa.me" not in code
    assert "api.whatsapp.com" not in code
    assert "web.whatsapp.com" not in code
    assert "iframe" not in code.lower()
    assert "whatsapp://send?text=" in code
    assert code.index("isMobile") < code.index("whatsapp://send?text=")


def test_share_failure_copies_text_and_notifies():
    # When navigator.share is unavailable or fails on desktop, the text is
    # copied to the clipboard and the user is told so, in these exact words.
    body = share_function_body()
    assert "navigator.clipboard.writeText" in body
    assert "הטקסט הועתק, אפשר להדביק בוואטסאפ" in body


def test_share_never_fails_summary_errors_fall_back_to_title_and_link():
    # The button must always produce a working share: if condensing the summary
    # throws on unexpected data, the message degrades to title + site link.
    body = share_function_body()
    assert "try{" in body and "}catch(" in body, "shareWhatsApp() lost its try/catch fallback"
    fallback = re.search(r"\}catch\([^)]*\)\{\s*lines = \[title, '', cta\];", body)
    assert fallback, "the catch branch must rebuild the message as [title, '', cta]"


def test_share_caps_url_length():
    # Browsers/WhatsApp silently reject absurdly long URLs — the message must be
    # trimmed (dropping summary lines, keeping title + link) instead of dying.
    assert "MAX_SHARE_URL_CHARS" in INDEX_HTML
    assert "MAX_SHARE_URL_CHARS" in share_function_body()


def test_published_reviews_are_shareable():
    """Every review currently in data.json must carry what the share message
    needs: a non-empty title and at least one bullet (summariesOf falls back to
    bullets when there is no authored summary)."""
    import json
    data_path = Path(__file__).resolve().parent.parent / "data.json"
    if not data_path.exists():
        return
    data = json.loads(data_path.read_text(encoding="utf-8"))
    keys = ("dailyPrep", "intradayUpdate", "dailySummary", "weeklySummary",
            "israelPrep", "israelSummary", "israelWeeklySummary")
    for key in keys:
        review = data.get(key)
        if not review:
            continue
        assert str(review.get("title", "")).strip(), f"{key}: empty title breaks the share message"
        sections = review.get("sections") or []
        content = str((sections[0] if sections else {}).get("content", ""))
        bullets = [l for l in content.split("\n") if l.strip()]
        assert bullets, f"{key}: no bullets — the share message would be empty"
