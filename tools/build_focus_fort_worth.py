#!/usr/bin/env python3
"""Build the special trek "Focus on Fort Worth: Local Politics in Tarrant County".

Clones the Chapter 18 platform (scoring, resume, integrity, report, a11y) and
replaces the chapter-specific content. Run from the repo root:

    python3 tools/build_focus_fort_worth.py
    python3 tools/audit_points.py .

Content is current as of late December 2026. Sources are listed on the trek's
Review page and in ELECTION-2026-UPDATE.md. House style for this trek: describe
what happened and present supporters' and critics' arguments side by side;
do not characterize motives beyond what officials themselves stated.
"""
import re, sys, html as _html

TEMPLATE = "Chapter 18 - The Texas Bureaucracy and Sunset Review (Trailblazer Trek).html"
OUT = "Focus on Fort Worth (Trailblazer Trek).html"
TITLE = "Focus on Fort Worth: Local Politics in Tarrant County"
c = open(TEMPLATE, encoding="utf-8").read()


def lo_box(o):
    items = "\n".join(f"                        <li>{x}</li>" for x in o)
    return ('                <div class="learning-objectives">\n'
            '                    <h4>&#127919; Learning Objectives</h4>\n'
            f'                    <ul>\n{items}\n                    </ul>\n                </div>\n')


def P(t):
    return f'                <p class="content-text">{t}</p>\n'


import os

STEW_IMG = "images/ol_stew_head.webp"
PHOTO_EXTS = (".jpg", ".jpeg", ".png", ".webp")


def figure(slot, fallback, alt, cap, credit=None):
    """Use images/<slot>.<ext> if a local photo has been added; otherwise the
    stock fallback image. See PHOTO-WISHLIST in ELECTION-2026-UPDATE.md."""
    src = fallback
    for ext in PHOTO_EXTS:
        if os.path.exists(os.path.join("images", slot + ext)):
            src = slot + ext
            break
    if src is None:
        return ""
    if credit is None or src == fallback:
        credit = "Source: Wikimedia Commons / Public Domain" if src == fallback else "Used with permission"
    return (f'                <figure class="chapter-image">\n'
            f'                    <img src="images/{src}" alt="{alt}" loading="lazy">\n'
            f'                    <figcaption>{cap}\n'
            f'                        <span class="img-credit">{credit}</span>\n'
            f'                    </figcaption>\n                </figure>\n')


def stew_pose(pose, width=None):
    """Full-body Ol' Stew art: present, idea, cactus, broke, or hammock."""
    w = width or (150 if pose == "hammock" else 84)
    return f'<img src="images/ol_stew_{pose}.webp" alt="" width="{w}" style="width:{w}px; height:auto; flex-shrink:0;" loading="lazy">'


def stew(text, pose="idea"):
    return ('                <div class="definition-box" style="display:flex; flex-wrap:wrap; gap:1rem; align-items:center;">\n'
            f'                    {stew_pose(pose)}\n'
            '                    <div style="flex:1 1 220px; min-width:0;">\n'
            '                        <div class="definition-term">Ol&#39; Stew says</div>\n'
            f'                        <div>{text}</div>\n'
            '                    </div>\n                </div>\n')


FLOCK = {
    "Ma Ferguson": ("ma_ferguson", "Coop manager and assignment editor", "a gray pigeon with an enormous silver bouffant and pearl earrings"),
    "Roberta": ("roberta", "Rafters correspondent, public meetings", "a pigeon in a judge&#39;s robe and powdered wig holding a gavel"),
    "Scout": ("scout", "Aerial reconnaissance", "a pigeon in an aviator cap and goggles with binoculars and a Texas flag patch"),
    "Farm-to-Market Fred": ("farm_to_market_fred", "Traffic and transportation", "a pigeon in an FM trucker cap and a high-visibility vest holding a traffic cone"),
    "Penny": ("penny", "Money desk", "a pigeon in spectacles, pearls, and a burgundy jacket clutching a money bag"),
    "Stormy": ("stormy", "Political weather", "a pigeon in a yellow raincoat and rain boots carrying a weather vane"),
    "Spindletop": ("spindletop", "Business desk", "a pigeon in an oilfield hard hat holding rolled-up plans"),
    "Sam Houston": ("sam_houston", "Housing and rooftops", "a pigeon in a cowboy hat, red bandana, and a vest with a star"),
    "Dewey": ("dewey", "Library and long explanations", "a pigeon in a bow tie and vest carrying a stack of books labeled Taxes, Bonds, Council, and Growth"),
    "Mockingbird": ("mockingbird", "Neighborhood desk", "a pigeon in a feathered hat and a cape embroidered with a mockingbird"),
    "Lady Bird": ("lady_bird", "Water and sewer", "a pigeon with an updo, pearls, and a blue dress holding a rolled blueprint"),
}


def pigeon(name, dateline, text):
    slug, beat, alt = FLOCK[name]
    return ('                <div class="definition-box" style="display:flex; flex-wrap:wrap; gap:1rem; align-items:flex-start; background:#fbf6e9; border-left:5px solid #b8860b;">\n'
            f'                    <img src="images/pigeon_{slug}.webp" alt="{name}, {alt}" width="84" style="width:84px; height:auto; flex-shrink:0;" loading="lazy">\n'
            '                    <div style="flex:1 1 220px; min-width:0;">\n'
            f'                        <div style="font-size:0.78rem; letter-spacing:0.08em; text-transform:uppercase; font-weight:700; color:#7a5c00;">&#128330;&#65039; Pigeon Post &middot; {dateline}</div>\n'
            f'                        <div class="definition-term" style="margin-top:0.15rem;">{name} <span style="font-weight:400; font-size:0.9em;">&mdash; {beat}</span></div>\n'
            f'                        <div>{text}</div>\n'
            '                    </div>\n                </div>\n')


def flock_roster(intro, lines):
    cells = "".join(
        '                        <div style="flex:1 1 150px; max-width:190px; text-align:center;">\n'
        f'                            <img src="images/pigeon_{FLOCK[n][0]}.webp" alt="{n}, {FLOCK[n][2]}" width="96" style="width:96px; height:auto;" loading="lazy">\n'
        f'                            <div style="font-weight:700;">{n}</div>\n'
        f'                            <div style="font-size:0.88rem;">{FLOCK[n][1]}. {line}</div>\n'
        '                        </div>\n' for n, line in lines)
    return ('                <div class="definition-box" style="background:#fbf6e9; border-left:5px solid #b8860b;">\n'
            '                    <div class="definition-term">&#128330;&#65039; Meet the Flock: the Pigeon Post newsroom</div>\n'
            f'                    <div>{intro}</div>\n'
            '                    <div style="display:flex; flex-wrap:wrap; gap:1rem; justify-content:center; margin-top:1rem;">\n'
            f'{cells}'
            '                    </div>\n                </div>\n')


GUIDES_CSS = """
        .guides-box { background:#ffffff; border-radius:15px; border-left:6px solid #b8860b; box-shadow:0 4px 20px rgba(0,0,0,0.08); margin-bottom:2rem; }
        .guides-box summary { cursor:pointer; padding:1.1rem 1.5rem; display:flex; align-items:center; gap:1rem; flex-wrap:wrap; list-style:none; }
        .guides-box summary::-webkit-details-marker { display:none; }
        .guides-box summary::after { content:"+"; margin-left:auto; font-size:1.8rem; line-height:1; font-weight:700; color:#00406e; }
        .guides-box[open] summary::after { content:"\\2212"; }
        .guides-box summary:focus-visible { outline:3px solid #b8860b; outline-offset:3px; border-radius:12px; }
        .guides-faces { display:flex; align-items:flex-end; flex-shrink:0; }
        .guides-faces img.stew { width:64px; height:64px; border-radius:50%; border:2px solid #005a87; }
        .guides-faces img.bird { width:52px; height:auto; margin-left:-10px; }
        .guides-title { flex:1 1 240px; min-width:0; }
        .guides-title b { display:block; font-size:1.2rem; color:#002b5c; }
        .guides-title span { font-size:0.92rem; color:#555555; }
        .guides-body { padding:0 1.5rem 1.5rem; }
        .guides-body h4 { color:#002b5c; margin:1.25rem 0 0.5rem; }
        .guides-flock { display:flex; flex-wrap:wrap; gap:1rem; justify-content:center; margin-top:1rem; }
        .guides-flock > div { flex:1 1 118px; max-width:190px; text-align:center; font-size:0.88rem; }
        .guides-flock img { width:96px; height:auto; }
        .guides-flock b { display:block; font-size:1rem; }
"""


def guides_box(g):
    cells = "".join(
        '                        <div>\n'
        f'                            <img src="images/pigeon_{FLOCK[n][0]}.webp" alt="{n}, {FLOCK[n][2]}" width="96" loading="lazy">\n'
        f'                            <b>{n}</b>\n'
        f'                            {FLOCK[n][1]}. {line}\n'
        '                        </div>\n' for n, line in g["lines"])
    return ('            <details class="guides-box">\n'
            '                <summary>\n'
            f'                    <span class="guides-faces"><img class="stew" src="{STEW_IMG}" alt=""><img class="bird" src="images/pigeon_ma_ferguson.webp" alt=""><img class="bird" src="images/pigeon_roberta.webp" alt=""></span>\n'
            '                    <span class="guides-title"><b>Meet your guides: Ol&#39; Stew and the Pigeon Post</b>'
            '<span>A retired professor and eleven messenger pigeons cover this county for you. Open this box to meet them. Optional, but they would like you to visit.</span></span>\n'
            '                </summary>\n'
            '                <div class="guides-body">\n'
            '                    <div style="display:flex; flex-wrap:wrap; gap:1rem; align-items:flex-start;">\n'
            f'                        <img src="images/ol_stew_cactus.webp" alt="Ol&#39; Stew, a cartoon figure in a gray cowboy hat, navy blazer, and red plaid shirt, holding a potted cactus and a paintbrush" width="124" style="width:124px; height:auto; flex-shrink:0;">\n'
            f'                        <div style="flex:1 1 260px; min-width:0;"><h4 style="margin-top:0;">Ol&#39; Stew, your guide</h4><p>{g["bio"]}</p></div>\n'
            '                    </div>\n'
            f'                    <h4>&#128330;&#65039; The Pigeon Post newsroom</h4>\n                    <p>{g["intro"]}</p>\n'
            f'                    <div class="guides-flock">\n{cells}                    </div>\n'
            f'                    <p style="margin-top:1.25rem; font-style:italic; text-align:center;">{g["foot"]}</p>\n'
            '                </div>\n            </details>\n\n')


def gamebox(title, text, url, label="Play Texas City Manager", icon="&#127918;", note="opens in a new tab; optional and not scored"):
    return ('                <div class="definition-box" style="display:flex; flex-wrap:wrap; gap:1rem; align-items:flex-start;">\n'
            f'                    {stew_pose("present")}\n'
            '                    <div style="flex:1 1 220px; min-width:0;">\n'
            f'                        <div class="definition-term">{icon} {title}</div>\n'
            f'                        <div>{text}</div>\n'
            f'                        <p style="margin:0.6rem 0 0;"><a href="{url}" target="_blank" rel="noopener"><strong>{label} &rarr;</strong></a> ({note})</p>\n'
            '                    </div>\n                </div>\n')


def link(label, url):
    return f'{label} <a href="{url}" target="_blank" rel="noopener">{url.split("//")[1].split("/")[0].replace("www.", "")}</a>'


def card(s, n, prompt, reveal, paras):
    b = "\n".join(f"                        <p>{p}</p>" for p in paras)
    return (f'                <div class="interactive-card" onclick="revealCard(this, \'card{s}-{n}\', 15)">\n'
            f'                    <div class="card-prompt">&#128269; Click to explore: {prompt}</div>\n'
            f'                    <div class="card-content">\n'
            f'                        <p><strong>+15 points!</strong> {reveal}</p>\n{b}\n'
            f'                    </div>\n                </div>\n')


def defbox(t, b):
    return (f'                <div class="definition-box">\n                    <div class="definition-term">{t}</div>\n'
            f'                    <div>{b}</div>\n                </div>\n')


def kc(s, n, q, opts, correct):
    o = "\n".join(
        f'                    <div class="kc-option" onclick="handleAnswer(this, {"true" if i == correct else "false"}, \'q{s}-{n}\', {50 if i == correct else 0})">{x}</div>'
        for i, x in enumerate(opts))
    return (f'                <div class="knowledge-check">\n                    <div class="kc-question">&#10067; {q}</div>\n{o}\n'
            f'                    <div class="feedback-box" id="feedback-q{s}-{n}"></div>\n                </div>\n')


# Reuse the live template's section tail (reflection box, complete button, gate
# message) so any hand fixes made to Chapter 18 carry over exactly.
_sec1 = c[c.find('<div id="section1" class="page">'):c.find('<!-- Section 2')]
_t0 = _sec1.rfind('<div style="text-align: center; margin-top: 2rem;">')
_tail1 = _sec1[_t0:]
_pm = re.search(r'(<div class="reflection-prompt">)(.*?)(</div>)', _tail1, flags=re.S)
if not _pm:
    sys.exit("template reflection prompt not found")


def tail(s, prompt):
    t = _tail1[:_pm.start(2)] + prompt + _tail1[_pm.end(2):]
    for a, b in [("reflection-section1", f"reflection-section{s}"), ("reflectionInput1", f"reflectionInput{s}"),
                 ("updateReflectionCount(1)", f"updateReflectionCount({s})"), ("reflectionCounter1", f"reflectionCounter{s}"),
                 ("reflectionSubmit1", f"reflectionSubmit{s}"), ("submitReflection(1)", f"submitReflection({s})"),
                 ("reflectionFeedback1", f"reflectionFeedback{s}"), ("completeSection(1)", f"completeSection({s})"),
                 ("Complete Section 1", f"Complete Section {s}"), ("sectionGate1", f"sectionGate{s}")]:
        if a not in t:
            sys.exit(f"template tail missing {a}")
        t = t.replace(a, b)
    return "                " + t.rstrip() + "\n"


def section(s, e, t, los, body, refl):
    head = (f'        <!-- Section {s}: {t} -->\n        <div id="section{s}" class="page">\n'
            f'            <button class="back-button" onclick="navigateToHome()">&larr; Back to Home</button>\n'
            f'            <div class="content-section">\n                <div class="section-header">\n'
            f'                    <span>{e}</span>\n                    <h2>{t}</h2>\n                </div>\n\n'
            f'{lo_box(los)}\n{body}')
    return head + tail(s, refl) + "\n"


S = {}
exec(compile(open("tools/focus_fort_worth_content.py", encoding="utf-8").read(), "focus_fort_worth_content.py", "exec"))


def pts(s):
    b = S[s]["body"]
    return (sum(int(x) for x in re.findall(r"revealCard\([^,]+,\s*'[^']+',\s*(\d+)", b))
            + sum(int(x) for x in re.findall(r"handleAnswer\([^,]+,\s*true,\s*'[^']+',\s*(\d+)", b)) + 75)


points = {s: pts(s) for s in S}
plain = {s: _html.unescape(S[s]["title"]) for s in S}

cards_html = "\n".join(
    f'                <div class="section-card" id="card{s}" onclick="navigateToSection({s})">\n'
    f'                    <div class="section-number">{s}</div>\n                    <h3>{S[s]["title"]}</h3>\n'
    f'                    <p>{desc[s]}</p>\n'
    f'                    <div class="points-indicator">&#127775; {points[s]} points available</div>\n                </div>\n' for s in S)


def sub1(pattern, repl, text, flags=0):
    new, n = re.subn(pattern, lambda m: repl, text, count=1, flags=flags)
    if n != 1:
        sys.exit(f"template pattern not found: {pattern[:60]}")
    return new


def rep1(old, new, text):
    if text.count(old) != 1:
        sys.exit(f"template string count != 1: {old[:60]}")
    return text.replace(old, new)


c = sub1(r"<title>[^<]*</title>", f"<title>{TITLE} - Tarrant County College Texas Government Trailblazer Trek</title>", c)
c = rep1("Tarrant County College Texas Government Trailblazer Trek: The Texas Bureaucracy &amp; Sunset Review</span>",
         "Tarrant County College Texas Government Trailblazer Trek: Focus on Fort Worth</span>", c)
HEAD_IMG = f'<img src="{STEW_IMG}" alt="" style="height:1.5em; width:1.5em; border-radius:50%; vertical-align:middle; margin-right:0.35em;">'
c = c.replace('<span class="hdr-full">&#127970; ', '<span class="hdr-full">' + HEAD_IMG).replace(
    '<span class="hdr-short">&#127970; ', '<span class="hdr-short">' + HEAD_IMG)
c = rep1("<h2>&#127970; Chapter 18: The Texas Bureaucracy and Sunset Review &#127749;</h2>",
         f'<h2><img src="{STEW_IMG}" alt="Ol&#39; Stew, your guide" style="height:2.2em; width:2.2em; border-radius:50%; vertical-align:middle; margin-right:0.4em; border:2px solid #ffffff;">Focus on Fort Worth: Local Politics in Tarrant County</h2>', c)
c = rep1("<p>Meet the agencies that actually carry out Texas law &mdash; and the tools Texans use to hold them accountable!</p>",
         "<p>A crash course in Fort Worth politics, with Ol&#39; Stew as your guide: the county, the city, the schools, and the neighbors who organize.</p>", c)
m = re.search(r'<div class="stat-icons">.*?</div>\s*</div>\s*</div>', c, flags=re.S)
if not m:
    sys.exit("stat icons not found")
icons = ('<div class="stat-icons">\n'
         '                    <div class="stat-icon">\n                        <span>&#127963;&#65039;</span>\n                        <div>County</div>\n                    </div>\n'
         '                    <div class="stat-icon">\n                        <span>&#127961;&#65039;</span>\n                        <div>City</div>\n                    </div>\n'
         '                    <div class="stat-icon">\n                        <span>&#127979;</span>\n                        <div>Schools</div>\n                    </div>\n'
         '                </div>')
c = c[:m.start()] + icons + c[m.end():]
c = rep1("<p>Enter your name to begin your journey through the Texas bureaucracy and Sunset review:</p>",
         "<p>Enter your name to begin your journey through Fort Worth and Tarrant County politics:</p>", c)
c = rep1("Your journey through the Texas bureaucracy and Sunset review begins now!",
         "Your journey through Fort Worth and Tarrant County politics begins now!", c)
FEDERAL_NOTE = ('            <div id="federalNote" hidden style="background:#eef3f8; border-left:5px solid #002b5c; border-radius:10px; padding:1rem 1.25rem; margin-bottom:2rem;">\n                <strong>&#127482;&#127480; Federal Government students:</strong> welcome. This trek was written for the Texas Government course, so when it mentions a chapter by number (for example, &ldquo;Chapter 10&rdquo;) it means a chapter of the Texas Government Trailblazer Trek. You do not need those chapters. Every idea you need is explained here. Watch for the ideas you already know from your own course: the First Amendment at public meetings, gerrymandering and <em>Rucho v. Common Cause</em>, voting access, midterm elections, and federalism. Submit your Completion Report the way your instructor directs.\n            </div>\n\n')
FEDERAL_JS = ('<script>\n/* Federal Government students arrive from the Federal index with ?from=federal.\n   Point the back link at that index, drop "Texas Government" from the visible\n   headers, and show a short note. document.title is left alone because the\n   integrity code is derived from it. */\n(function () {\n    var FED = "https://professorjaredalanstewart.github.io/tcc-govt-modules/";\n    var from = null;\n    try {\n        from = new URLSearchParams(location.search).get("from");\n        if (from === "federal" || from === "texas") { sessionStorage.setItem("ffwFrom", from); }\n        else { from = sessionStorage.getItem("ffwFrom"); }\n    } catch (e) { /* storage blocked: fall back to the URL only */ }\n    if (from !== "federal") return;\n    var back = document.getElementById("backToList");\n    if (back) { back.href = FED; back.innerHTML = "&#8592; Federal Trek"; back.hidden = false; back.setAttribute("data-federal", "1"); }\n    var els = document.querySelectorAll(".hdr-full, .hdr-short, .report-header-bar h1");\n    for (var i = 0; i < els.length; i++) { els[i].innerHTML = els[i].innerHTML.replace("Texas Government Trailblazer Trek", "Trailblazer Trek"); }\n    var note = document.getElementById("federalNote");\n    if (note) { note.hidden = false; }\n})();\n</script>\n')
c = rep1('            <div class="name-input-section">', guides_box(guides) + FEDERAL_NOTE + '            <div class="name-input-section">', c)
c = rep1("</body>", FEDERAL_JS + "</body>", c)
c = rep1(".catch(function () { el.hidden = true; });", ".catch(function () { if (!el.getAttribute('data-federal')) el.hidden = true; });", c)
c = rep1(".then(function (r) { if (!r || !r.ok) { el.hidden = true; } })", ".then(function (r) { if ((!r || !r.ok) && !el.getAttribute('data-federal')) { el.hidden = true; } })", c)
c = rep1("</head>", "    <style>" + GUIDES_CSS + "    </style>\n</head>", c)
g = re.search(r'(<div class="section-grid">\n)(.*?)(\n\s*</div>\s*\n\s*<div style="text-align: center; margin-top: 2rem;">)', c, flags=re.S)
if not g:
    sys.exit("grid not found")
c = c[:g.start(2)] + cards_html.rstrip("\n") + c[g.end(2):]

st = c.find('<!-- Section 1')
en = c.find('<div id="chapterReview" class="page">')
if st == -1 or en == -1:
    sys.exit("section anchors missing")
c = c[:st] + "".join(section(s, S[s]["emoji"], S[s]["title"], S[s]["los"], S[s]["body"], S[s]["refl"]) for s in S) + "        " + c[en:]

blk = "\n".join(f"                {s}: {{ earned: 0, max: {points[s]} }}{',' if s < len(S) else ''}" for s in S)
c, n = re.subn(r"(\n\s+1: \{ earned: 0, max: \d+ \},\n(?:\s+\d+: \{ earned: 0, max: \d+ \},?\n)+)", lambda m: "\n" + blk + "\n", c, count=1)
if n != 1:
    sys.exit("sectionPoints block not found")

# Completion-report: subtitle, per-section table rows, description line.
c = rep1('<p class="report-subtitle">Chapter 18: The Texas Bureaucracy and Sunset Review</p>',
         f'<p class="report-subtitle">{TITLE}</p>', c)
c = rep1("completion of Chapter 18: The Texas Bureaucracy and Sunset Review.", f"completion of {TITLE}.", c)
rows = re.findall(r'[ \t]*<tr><td>\d+</td><td>[^<]*</td><td id="status\d+">.*?</tr>\n', c)
if len(rows) != 8:
    sys.exit(f"expected 8 report rows, found {len(rows)}")
first = c.find(rows[0]); last = c.find(rows[-1]) + len(rows[-1])
indent = re.match(r"[ \t]*", rows[0]).group(0)
status = re.search(r'<td id="status1">(.*?)</td>', rows[0]).group(1)
new_rows = "".join(
    f'{indent}<tr><td>{s}</td><td>{S[s]["title"]}</td><td id="status{s}">{status}</td><td id="points{s}">0/{points[s]}</td><td id="time{s}">--:--</td></tr>\n'
    for s in S)
c = c[:first] + new_rows + c[last:]

gloss = "\n".join(f'                    <dt style="font-weight:700; margin-top:0.6rem;">{t}</dt>\n                    <dd style="margin:0.1rem 0 0 1rem;">{d}</dd>' for t, d in terms)
rev_html = "\n".join(f'                <details style="margin:0.4rem 0; padding:0.5rem 0.85rem; background:#eef3f8; border-radius:6px;">\n                    <summary style="cursor:pointer; font-weight:600;">{i}. {q}</summary>\n                    <p style="margin:0.4rem 0 0;"><strong>Answer:</strong> {a}</p>\n                </details>' for i, (q, a) in enumerate(reviews, 1))
crit_html = "\n".join(f'                    <li style="margin:0.35rem 0;">{q}</li>' for q in crit)
refs_html = "\n".join(f'                    <li style="margin:0.35rem 0;">{r}</li>' for r in refs)
page = f'''<div id="chapterReview" class="page">
            <button class="back-button" onclick="navigateToHome()">&larr; Back to Home</button>
            <div class="content-section">
                <div class="section-header">
                    <span>&#128214;</span>
                    <h2>Review &amp; Resources</h2>
                </div>
                <p>Use this page to review Focus on Fort Worth. It gathers the summary, key terms, self-check review questions, critical-thinking prompts, and sources. This page is for study only and is not scored. Content is current as of late December 2026; officeholders and election dates change, so confirm current details with the sources below.</p>

                <h3>&#128221; Summary</h3>
                <p>{summary}</p>

                <h3>&#128273; Key Terms</h3>
                <div class="info-box">
                    <dl style="margin:0;">
{gloss}
                    </dl>
                </div>

                <h3>&#9989; Review Questions</h3>
                <p>Test your recall, then click each question to reveal the answer.</p>
{rev_html}

                <h3>&#129300; Critical-Thinking Questions</h3>
                <p>These open-ended questions have no single correct answer; use them for discussion or writing.</p>
                <ul>
{crit_html}
                </ul>

                <h3>&#128218; Sources &amp; Further Study</h3>
                <ul>
{refs_html}
                </ul>
            </div>
        </div>

        '''
rs = c.find('<div id="chapterReview" class="page">'); rr = c.find('<div id="reportPage" class="page">')
if rs == -1 or rr == -1:
    sys.exit("review anchors missing")
c = c[:rs] + page + c[rr:]


def words(h):
    return len(_html.unescape(re.sub(r"<[^>]+>", " ", h)).split())


lines = []
for s in S:
    b = S[s]["body"]
    cards = re.findall(r"revealCard\(this, '([^']+)'", b)
    qs = []
    for q in re.findall(r"handleAnswer\(this, (?:true|false), '([^']+)'", b):
        if q not in qs:
            qs.append(q)
    lines.append(f"            '{s}': {{ cards: [{','.join(repr(x) for x in cards)}], questions: [{','.join(repr(x) for x in qs)}], minSeconds: {max(90, min(240, round(words(b) * 0.3)))} }}")
m = re.search(r"        const sectionElements = \{.*?\n        \};", c, flags=re.S)
if not m:
    sys.exit("sectionElements not found")
c = c[:m.start()] + "        const sectionElements = {\n" + ",\n".join(lines) + "\n        };" + c[m.end():]

for leftover in ("Chapter 18", "Sunset", "ureaucracy"):
    hits = [x.start() for x in re.finditer(leftover, c)]
    if hits:
        ctx = " | ".join(re.sub(r"\s+", " ", c[h - 60:h + 60]) for h in hits[:4])
        sys.exit(f"template text left behind ({leftover}, {len(hits)}): {ctx}")

open(OUT, "w", encoding="utf-8").write(c)
print("Built", OUT)
print("points:", points, "total:", sum(points.values()))
print("words:", sum(words(S[s]["body"]) for s in S))
