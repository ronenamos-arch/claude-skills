"""Render the connectors pages: connectors/, connectors/composio/, connectors/zapier/.

Usage:  python build/render_connectors.py
Standalone on purpose: build.py is not touched, so the skill pages stay as they are.
"""
import re
from common import (CATALOG, COMMUNITY_NAME, ROOT, aurora_html, esc, footer_html,
                    load_json, page_shell, write_text)
from render_hub import course_cards_html, freebies_html, topbar_buttons_html

OUT = ROOT / "connectors"

# Verified against official sources on 2026-12-02. Source URLs are shown on the page.
GW = "https://support.claude.com/en/articles/10166901-use-google-workspace-connectors"
BASIC = [
    {"icon": "✉️", "name": "Gmail",
     "what": "מחפש וקורא מיילים, מנסח טיוטות, ויכול לשלוח ולענות. כברירת מחדל Claude מבקש אישור לפני כל שליחה.",
     "ask": "תמצא לי את המייל האחרון מהספק על חשבונית שלא שולמה", "src": GW},
    {"icon": "📅", "name": "Google Calendar",
     "what": "מציג אירועים, יוצר ומעדכן פגישות, ומוצא זמן פנוי משותף למשתתפים.",
     "ask": "תמצא לי שעה פנויה השבוע לפגישת סגירת חודש עם שלושה משתתפים", "src": GW},
    {"icon": "📁", "name": "Google Drive",
     "what": "מחפש וקורא מסמכים, גיליונות ו-PDF, ושומר קבצים ש-Claude יצר.",
     "ask": "תקרא את הגיליון של התקציב בדרייב ותגיד מה חריג", "src": GW},
    {"icon": "🪟", "name": "Microsoft 365",
     "what": "Outlook, יומן, OneDrive, ובחשבון עבודה או לימודים גם SharePoint ו-Teams.",
     "ask": "תסכם לי את המיילים מהלקוח הזה ב-Outlook מהחודש האחרון",
     "src": "https://support.claude.com/en/articles/15183774-connect-to-microsoft-365"},
]
BASIC_NOTE = [
    "בחשבון עבודה או לימודים, קודם צריך אישור חד-פעמי של מנהל ה-IT.",
    "בתוכניות Team ו-Enterprise, בעל הארגון ב-Claude צריך להפעיל את הקונקטור.",
    "ב-Claude יש קונקטורים נוספים: אפשר לעבור על הרשימה ב-Customize ואז Connectors.",
]

VENDORS = [
    {"icon": "⚡", "name": "Zapier", "page": "zapier/",
     "what": "מחבר את Claude לאפליקציות אחרות דרך חשבון Zapier, כדי להפעיל פעולות בלי לצאת מהשיחה."},
    {"icon": "🧰", "name": "Composio", "page": "composio/",
     "what": "חיבור אחד ל-Claude שדרכו מחברים אפליקציות נוספות לפי הצורך, עם אישור נפרד לכל אפליקציה."},
    {"icon": "📣", "name": "Buffer",
     "what": "מנהל פוסטים לרשתות חברתיות מתוך Claude: טיוטות, תזמון ורשימת הערוצים שלך.",
     "steps": ["ב-Claude נכנסים ל-Customize ואז Connectors", "מחפשים Buffer ובוחרים בו", "לוחצים Connect, נכנסים ל-Buffer ומאשרים גישה"],
     "ask": "תיצור טיוטת פוסט ב-Buffer לערוץ שלי",
     "note": "החיבור הוא ב-OAuth, בלי מפתח API.",
     "src": "https://developers.buffer.com/guides/integrations/claude.html"},
    {"icon": "🎨", "name": "Canva",
     "what": "מחפש, יוצר, ממלא ומייצא עיצובים ב-Canva ישירות מ-Claude, כולל יצירת עיצוב חדש.",
     "steps": ["ב-Claude נכנסים ל-Customize ואז Connectors", "מחפשים Canva ובוחרים בו", "מתחברים לחשבון Canva ומאשרים גישה"],
     "ask": "תיצור לי מצגת קצרה ב-Canva מהסיכום הזה",
     "note": "החיבור הוא כמו בשאר הקונקטורים בספרייה.",
     "src": "https://claude.com/marketplace/connectors/canva"},
    {"icon": "🐙", "name": "GitHub",
     "what": "מוסיף ל-Claude מאגר קוד (repo) לשיחה או לפרויקט, כדי שיוכל לענות על שאלות על הקוד.",
     "steps": ["ב-Claude פותחים את דף האינטגרציה של GitHub ולוחצים Connect או Add", "בשיחה לוחצים על + ואז Add from GitHub", "בוחרים ריפו ושולחים שאלה"],
     "ask": "תסביר לי מה עושה הריפו הזה ואיפה הלוגיקה של הדוחות",
     "note": "Claude קורא שמות קבצים ותוכן בלבד. הוא לא רואה היסטוריית קומיטים, Pull Requests או Issues. לעריכת קוד ולפתיחת Pull Requests משתמשים ב-Claude Code.",
     "src": "https://claude.com/docs/connectors/github"},
    {"icon": "📓", "name": "NotebookLM",
     "what": "גוגל מציעה שרת MCP רשמי ליצירת מחברות והוספת מקורות. בגוגל קוראים לו Gemini Notebook API.",
     "steps": ["מפעילים את ה-API בפרויקט Google Cloud", "נכנסים עם חשבון גוגל אישי ומנפיקים טוקן עם ההרשאה notebook", "מוסיפים את השרת notebook.googleapis.com/mcp לכלי שתומך ב-MCP, למשל Claude Code"],
     "ask": "תיצור מחברת חדשה ותוסיף אליה את הכתובת הזו כמקור",
     "note": "ההגדרה מיועדת למפתחים ודורשת פרויקט Google Cloud. לפי התיעוד נדרש חשבון גוגל אישי, וחשבונות Workspace עדיין לא נתמכים.",
     "src": "https://developers.google.com/notebook/docs/mcp"},
]

KPI = {
    "icon": "📊", "name": "K-φ",
    "what": "K-φ הוא מנוע חישוב שמקבל ייצוא חשבונאי (יומן ראשי או מאזן בוחן) ומחזיר דוחות ומדדים כספיים בתוך השיחה.",
    "gives": ["דוח רווח והפסד ומאזן, ויותר מ-20 מדדים (KPI)",
              "בדיקת קובננטים בנקאיים לפי ספים שמגדירים",
              "הסבר לכל מדד, עם הנוסחה והחשבונות שמאחוריו",
              "המספרים מחושבים במנוע קבוע, ואותו קובץ נותן אותן תוצאות בכל פעם"],
    "ask": "הנה היומן הראשי שלי, תחשב לי מדדי נזילות ותבדוק קובננטים בנקאיים",
    "steps": ["ב-Claude נכנסים ל-Customize ואז Connectors",
              ("לוחצים Add custom connector ומדביקים את הכתובת הזו:", "https://mcp.k-phi.com/mcp"),
              "מדביקים יומן ראשי בשיחה ומבקשים ניתוח"],
    "notes": [
        "אין צורך בחשבון או במפתח. כל ניתוח נשמר 24 שעות ואז נמחק, אלא אם מאשרים מייל.",
        "הקובץ עובר דרך Claude לפני שהוא מגיע ל-K-φ. לפני העלאת נתוני לקוח אמיתיים כדאי לבדוק את מדיניות הפרטיות.",
        "כרגע עובד טוב יותר עם שמות חשבונות באנגלית.",
        "בקובץ עם כמה חברות הסכום הוא חיבור פשוט, בלי המרת מטבע ובלי ביטול עסקאות בין-חברתיות.",
    ],
    "src": "https://k-phi.com/mcp",
}

COMPOSIO = {
    "icon": "🧰", "name": "Composio", "slug": "composio",
    "tagline": "חיבור אחד ל-Claude, ומשם מחברים אפליקציות נוספות לפי הצורך",
    "what": ["Composio Connect הוא שרת MCP אחד (connect.composio.dev/mcp). לפי התיעוד שלהם הוא נותן גישה ליותר מ-1,500 אפליקציות, למשל Gmail, Notion, Slack, GitHub ו-Linear.",
             "במקום להציג ל-Claude כל כלי של כל אפליקציה, הוא חושף 7 כלים כלליים, שמגלים מה זמין, מאשרים אפליקציה לפי הצורך ומריצים פעולות. בפעם הראשונה שאפליקציה נדרשת, Composio יוצר קישור התחברות שמאשרים בדפדפן, ומשם החיבור נשמר."],
    "steps": ["ב-Claude נכנסים ל-Settings ואז Connectors ואז Add\u00a0custom\u00a0connector (בדסקטופ גם דרך + בשדה ההודעה)",
              ("בשדה השם כותבים Composio, ובשדה הכתובת מדביקים את הכתובת הזו. אחר כך לוחצים Add:", "https://connect.composio.dev/mcp"),
              "נפתח חלון בדפדפן: נכנסים ל-Composio ומאשרים. אחר כך מאשרים כל אפליקציה בנפרד כש-Claude מבקש אותה"],
    "ask": "תחפש ב-Gmail חשבוניות ספקים שלא שולמו ותכין לי רשימה",
    "ask_note": "אפשר לשנות את הניסוח לפי מה שאתם צריכים. הדוגמה מניחה שהאפליקציות הרלוונטיות מחוברות דרך Composio.",
    "check": ["ב-Claude בחשבון Free אפשר להוסיף קונקטור מותאם אחד בלבד (לפי מרכז העזרה של Claude).",
              "כל אפליקציה שמחברים מקבלת הרשאות לפי מה שמאשרים בה. כדאי לעבור על ההרשאות לפני האישור.",
              ("price", "מחירים ומגבלות שימוש של Composio: באתר של Composio", "https://composio.dev")],
    "sources": [("מדריך ההתחברות של Composio ל-Claude", "https://composio.dev/claude"),
                ("התיעוד של Composio Connect", "https://docs.composio.dev/docs/composio-connect"),
                ("קונקטורים מותאמים ב-Claude", "https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities")],
}

ZAPIER = {
    "icon": "⚡", "name": "Zapier", "slug": "zapier",
    "tagline": "מחברים את Claude ל-Zapier ומפעילים פעולות באפליקציות אחרות",
    "what": ["Zapier MCP מאפשר ל-Claude לבצע פעולות באפליקציות שמחוברות לחשבון Zapier שלך, למשל לשלוח מייל, ליצור משימה, לעדכן רשומה או לחפש נתונים.",
             "החיבור נעשה מתוך Claude: מוסיפים את הקונקטור של Zapier ומתחברים. בפעם הראשונה Zapier יוצר לך שרת ברירת מחדל בעצמו, ואין צורך ליצור אותו מראש."],
    "steps": [("בצ'אט חדש ב-Claude מדביקים את ההודעה הזו ושולחים. Claude יציג כרטיס של Zapier:",
               "Connect to Zapier MCP for me. If I haven't already connected to Zapier, prompt me to install the connector. After the connector is installed, use the Zapier MCP list skills tool to find the onboarding skill then run it to set me up in a flash!"),
              "בכרטיס של Zapier לוחצים Connect, ונפתח מסך ההרשאה. שם קודם לוחצים Copy prompt, שמעתיק הודעת פתיחה. עד שלוחצים עליו, הכפתור Continue לא פעיל. אחר כך לוחצים Continue",
              "בוחרים את חשבון ה-Zapier (אם יש כמה), לוחצים Allow וחוזרים אל Claude",
              "מדביקים בשיחה את ההודעה שהעתקתם בשלב 2 ושולחים. Claude מתחיל להריץ את ההיכרות הראשונית של Zapier"],
    "ask": "תשלח לי תזכורת במייל כל פעם שנוספת שורה חדשה בגיליון ההוצאות",
    "ask_note": "אפשר לשנות את הניסוח לפי מה שאתם צריכים. מה שאפשר לבצע תלוי באפליקציות ובכלים שמופעלים בחשבון ה-Zapier שלכם.",
    "check": ["צריך חשבון Zapier. אפשר לפתוח אחד בזמן ההתחברות. תוכנית Claude יכולה להיות כל תוכנית, כולל Free.",
              "בתוכניות Team ו-Enterprise, בעל הארגון ב-Claude צריך להפעיל את Zapier קודם, וכל חבר מתחבר בנפרד.",
              "חיבור אחד משרת את הצ'אט, את Claude Desktop ואת Cowork. השימוש ב-Cowork דורש תוכנית בתשלום.",
              ("price", "מחירים ומגבלות שימוש של Zapier: באתר של Zapier", "https://zapier.com/mcp")],
    "sources": [("התחברות של Zapier MCP ל-Claude", "https://docs.zapier.com/mcp/get-started/connect/claude"),
                ("Zapier MCP: התחלה מהירה", "https://docs.zapier.com/mcp/get-started/quickstart")],
}

# Official logos (site icons from each vendor's own domain), fetched 2026-12-02 (assets/connectors/<key>.webp).
SHOTS = {
    "gmail": ("https://workspace.google.com/products/gmail/", "workspace.google.com", "Gmail"),
    "calendar": ("https://workspace.google.com/products/calendar/", "workspace.google.com", "Google Calendar"),
    "drive": ("https://workspace.google.com/products/drive/", "workspace.google.com", "Google Drive"),
    "m365": ("https://www.microsoft.com/en-us/microsoft-365", "microsoft.com", "Microsoft 365"),
    "buffer": ("https://buffer.com/", "buffer.com", "Buffer"),
    "canva": ("https://www.canva.com/", "canva.com", "Canva"),
    "github": ("https://github.com/", "github.com", "GitHub"),
    "notebooklm": ("https://notebooklm.google/", "notebooklm.google", "NotebookLM"),
    "zapier": ("https://zapier.com/", "zapier.com", "Zapier"),
    "composio": ("https://composio.dev/", "composio.dev", "Composio"),
    "kphi": ("https://k-phi.com/", "k-phi.com", "K-φ"),
}
KEYS = {"Gmail": "gmail", "Google Calendar": "calendar", "Google Drive": "drive", "Microsoft 365": "m365",
        "Buffer": "buffer", "Canva": "canva", "GitHub": "github", "NotebookLM": "notebooklm",
        "Zapier": "zapier", "Composio": "composio", "K-φ": "kphi"}


def shot_html(name, prefix="", big=False):
    key = KEYS[name]
    url, dom, label = SHOTS[key]
    cls = "cx-pic big" if big else "cx-pic"
    return (f'<a class="{cls}" href="{url}" target="_blank" rel="noopener" aria-label="האתר הרשמי של {esc(label)}">'
            f'<img src="{prefix}assets/connectors/{key}.webp" width="256" height="256" loading="lazy" '
            f'alt="הלוגו של {esc(label)}"></a>')


def head(name, title_html, prefix="../"):
    return f'<div class="cx-head">{shot_html(name, prefix)}<span class="cx-t">{title_html}</span></div>'


CSS_LINK = '<link rel="stylesheet" href="{p}assets/connectors.css">'


def host(u):
    from urllib.parse import urlparse
    return urlparse(u).netloc.replace('www.','')


def src_link(url, label="מקור רשמי"):
    return f'<a class="cx-src" href="{esc(url)}" target="_blank" rel="noopener">{label} ↗</a>'


def ltr(text):
    """Escape, then keep URLs left-to-right inside Hebrew text."""
    import re
    return re.sub(r"(https?://[^\s<]+)", r'<bdi dir="ltr">\1</bdi>', esc(text))


_box_n = [0]


def steps_html(steps):
    out = []
    for st in steps:
        text, box = (st, None) if isinstance(st, str) else st
        extra = ""
        if box:
            _box_n[0] += 1
            bid = f"cx-box-{_box_n[0]}"
            url_cls = "" if " " in box else " cx-url"
            extra = (f'<div class="promptbox cx-box"><button class="copybtn" type="button" data-copy="{bid}">העתק</button>'
                     f'<pre id="{bid}" class="ltr{url_cls}">{esc(box)}</pre></div>')
        out.append(f"<li>{ltr(text)}{extra}</li>")
    return '<ol class="steps">' + "".join(out) + "</ol>"


def basic_card(c):
    return f"""<li class="cx-card reveal">
  {head(c['name'], esc(c['name']))}
  <span class="cx-d">{esc(c['what'])}</span>
  <span class="cx-ask">לדוגמה: "{esc(c['ask'])}"</span>
  {src_link(c['src'])}
</li>"""


def vendor_card(c):
    if c.get("page"):
        return f"""<li class="cx-card cx-link reveal">
  {head(c['name'], esc(c['name']) + ' <span class="badge ext">דף נפרד ↗</span>')}
  <span class="cx-d">{esc(c['what'])}</span>
  <a class="cx-go" href="{esc(c['page'])}">לדף של {esc(c['name'])} ←</a>
</li>"""
    note = f'<span class="cx-note">{esc(c["note"])}</span>' if c.get("note") else ""
    return f"""<li class="cx-card reveal">
  {head(c['name'], esc(c['name']))}
  <span class="cx-d">{esc(c['what'])}</span>
  <details class="cx-how"><summary>איך מחברים</summary>{steps_html(c['steps'])}
    <span class="cx-ask">לדוגמה: "{esc(c['ask'])}"</span>{note}
    <span class="cx-docs">{src_link(c['src'], 'תיעוד רשמי')}</span></details>
</li>"""


def cta_html(prefix):
    cat = load_json(CATALOG)
    return freebies_html(cat.get("freebies", []), prefix) + course_cards_html(cat.get("course_cards", []), prefix)


GUMROAD_URL = "https://ronenamos.gumroad.com/"
WA_URL = "https://chat.whatsapp.com/F1Y1Q35QIZ3L6rcrXuEnNN"


def cx_buttons():
    return ('<div class="topbtns">'
            f'<a class="tb tb-solid" href="{GUMROAD_URL}" target="_blank" rel="noopener">המדריכים והטמפלטים שלי</a>'
            '<a class="tb tb-outline" href="#my-courses">הקורסים שלי</a>'
            '<a class="tb tb-outline" href="#free-guides">מדריכים חינמיים</a></div>')


def community_html():
    return f"""<section class="cx-community reveal"><div class="cx-comm-in">
  <p class="cx-comm-eyebrow">קהילה</p>
  <h2>הקהילה בוואטסאפ</h2>
  <p>קהילת וואטסאפ חינמית של אנשי כספים שעובדים עם AI.</p>
  <a class="btn cx-wa" href="{WA_URL}" target="_blank" rel="noopener">להצטרפות לקהילה בוואטסאפ</a>
</div></section>"""


def topbar(prefix, here):
    return f"""<div class="topbar rise"><nav class="crumbs"><a href="{prefix}">→ כל הסקילים</a>
  <span class="sep">/</span> {here}</nav>{cx_buttons()}</div>"""


def shell(title, desc, icon, body, prefix, path):
    html = page_shell(title, desc, icon, f"{prefix}assets/site.css", body,
                      [f"{prefix}assets/motion.js"], page_path=path)
    html = re.sub("([\u05d0-\u05ea])-(?=[A-Za-z\u03c6])", "\\1-\u2060", html)
    html = html.replace("<body>", '<body class="cx">', 1)
    return html.replace("</head>", CSS_LINK.format(p=prefix) + "\n</head>", 1)


def hub():
    k = KPI
    kn = "".join(f"<li>{esc(n)}</li>" for n in k["notes"])
    kg = "".join(f"<li>{esc(n)}</li>" for n in k["gives"])
    body = "\n".join([
        aurora_html(dim=True), '<div class="wrap">',
        topbar("../", "<span>קונקטורים</span>"),
        f"""<header class="hero hero-skill cx-hero"><figure class="cx-banner" aria-hidden="true"><img src="../assets/connectors/banner.webp" width="820" height="528" alt=""></figure><div class="hero-text">
  <p class="eyebrow rise">AI Finance Transformation</p>
  <h1 class="rise">קונקטורים ל-Claude</h1>
  <p class="sub rise">קונקטורים (חיבורים) מאפשרים ל-Claude לעבוד עם המייל, היומן, הקבצים והכלים שאתם כבר משתמשים בהם. לכל קונקטור: הסבר קצר, דוגמה ושלבי חיבור.</p>
  <div class="cta rise"><a class="btn" href="#basics">הבסיס שכולם מכירים</a></div>
</div>
</header>""",
        '<div class="cx-light">',
        f"""<section class="reveal" id="basics"><h2>הבסיס שכולם מכירים</h2>
<p class="muted">החיבור הרגיל: ב-Claude נכנסים ל-Customize ואז Connectors, בוחרים את השירות, לוחצים Connect ומתחברים לחשבון.</p>
<ul class="cx-grid cx-grid4">{"".join(basic_card(c) for c in BASIC)}</ul>
<aside class="cx-callout"><h3>חשבון עבודה של Microsoft</h3><ul class="cx-warn">{"".join(f"<li>{esc(n)}</li>" for n in BASIC_NOTE)}</ul></aside></section>""",
        f"""<section class="reveal"><h2>כלים וספקים</h2>
<p class="muted">Zapier ו-Composio מחברים אפליקציות רבות דרך חיבור אחד, ולכל אחד מהם יש דף משלו.</p>
<ul class="cx-grid">{"".join(vendor_card(c) for c in VENDORS)}</ul></section>""",
        f"""<section class="reveal" id="special"><h2>מיוחד: K-φ לדוחות כספיים</h2>
<div class="card cx-kcard">
  <div class="cx-head big">{shot_html('K-φ', '../')}<p class="cx-big">{esc(k['name'])}</p></div>
  <p>{esc(k['what'])}</p>
  <h3>מה הוא עושה, לפי K-φ</h3><ul class="checks">{kg}</ul>
  <h3>איך מחברים</h3>{steps_html(k['steps'])}
  <p class="say">"{esc(k['ask'])}"</p>
  <h3>מה כדאי לדעת לפני שמתחילים</h3><ul class="cx-warn">{kn}</ul>
  <p>{src_link(k['src'], 'התיעוד של K-φ')}</p>
</div></section>""",
        '</div>',
        community_html(), cta_html("../"), footer_html(rights=True), "</div>",
    ])
    write_text(OUT / "index.html", shell(
        f"קונקטורים ל-Claude · {COMMUNITY_NAME}",
        "קונקטורים ל-Claude: Gmail, Google Calendar, Microsoft 365, Zapier, Composio, Buffer, Canva, GitHub, NotebookLM ו-K-φ, עם דוגמה ושלבי חיבור.",
        "", body, "../", "connectors/"))


def detail(p):
    srcs = "".join(f"<li>{src_link(u, esc(t))}</li>" for t, u in p["sources"])
    paras = "".join(f"<p>{esc(x)}</p>" for x in p["what"])
    checks = "".join(
        f'<li><a href="{esc(x[2])}" target="_blank" rel="noopener">{esc(x[1])} ↗</a></li>' if isinstance(x, tuple)
        else f"<li>{esc(x)}</li>" for x in p["check"])
    body = "\n".join([
        aurora_html(dim=True), '<div class="wrap">',
        topbar("../../", f'<a href="../">קונקטורים</a> <span class="sep">/</span> <span>{esc(p["name"])}</span>'),
        f"""<header class="hero hero-skill cx-hero"><figure class="cx-banner" aria-hidden="true"><img src="../../assets/connectors/banner.webp" width="820" height="528" alt=""></figure><div class="hero-text">
  <p class="eyebrow rise">AI Finance Transformation</p>
  <h1 class="rise">{esc(p['name'])} ב-Claude</h1>
  <p class="sub rise">{esc(p['tagline'])}</p>
  <div class="cta rise"><a class="btn" href="#connect">איך מחברים</a>
  <a class="btn ghost" href="../"><span aria-hidden="true">→</span><span>לכל הקונקטורים</span></a></div>
</div></header>""",
        '<div class="cx-light">',
        f'<section class="reveal"><h2>מה זה</h2><div class="card prose"><div class="cx-head big">{shot_html(p["name"], "../../")}<span class="cx-big">{esc(p["name"])}</span></div>{paras}</div></section>',
        f'<section id="connect" class="reveal"><h2>איך מחברים</h2><div class="card">{steps_html(p["steps"])}</div></section>',
        f"""<section class="reveal"><h2>דוגמה לניסוח</h2>
<ul class="says"><li class="say">"{esc(p['ask'])}"</li></ul>
<p class="muted">{esc(p['ask_note'])}</p></section>""",
        f'<section class="reveal"><h2>מה כדאי לדעת</h2><div class="card"><ul class="cx-warn">{checks}</ul></div></section>',
        f'<section class="reveal"><h2>מקורות רשמיים</h2><ul class="cx-srcs">{srcs}</ul></section>',
        '</div>',
        '<nav class="back"><a class="btn ghost" href="../"><span aria-hidden="true">→</span><span>לכל הקונקטורים</span></a></nav>',
        cta_html("../../"), footer_html(rights=True), "</div>",
    ])
    write_text(OUT / p["slug"] / "index.html", shell(
        f"{p['name']} ב-Claude · {COMMUNITY_NAME}", p["tagline"], "", body, "../../",
        f"connectors/{p['slug']}/"))


if __name__ == "__main__":
    hub()
    detail(COMPOSIO)
    detail(ZAPIER)
    bad = [str(f) for f in OUT.rglob("index.html") if any(d in f.read_text(encoding="utf-8") for d in ("—", "–"))]
    print("OK", "dashes in:" if bad else "no dashes", bad)
