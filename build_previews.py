#!/usr/bin/env python3
import os

ROOT = "/Users/chenli/Documents/vibe coding/beautiful html slides"
TPL = os.path.join(ROOT, "beautiful-html-templates", "templates")
OUT = os.path.join(ROOT, "previews")
os.makedirs(OUT, exist_ok=True)

CJK_LINK = ('<link href="https://fonts.googleapis.com/css2?'
            'family=Noto+Sans+SC:wght@400;500;700;900&'
            'family=Noto+Serif+SC:wght@500;700;900&display=swap" rel="stylesheet">')

def build(slug, cut_marker, close_tags, cjk_css, replacements, out_name):
    src = open(os.path.join(TPL, slug, "template.html"), encoding="utf-8").read()
    head, body = src.split("<body>", 1)
    # inject CJK font link + fallback override right before </style> (end of head styles)
    inject = CJK_LINK + "\n<style id=\"cjk-fallback\">\n" + cjk_css + "\n</style>\n"
    # place after the closing </head> tag's preceding </style>
    head = head.replace("</head>", inject + "</head>", 1)
    # cut body to first slide only
    idx = body.index(cut_marker)
    cover = body[:idx]
    for a, b in replacements:
        assert a in cover, f"[{slug}] missing: {a!r}"
        cover = cover.replace(a, b, 1)
    out = head + "<body>" + cover + close_tags
    path = os.path.join(OUT, out_name)
    open(path, "w", encoding="utf-8").write(out)
    print("wrote", path)

# ---------- Daisy Days ----------
build(
    "daisy-days",
    cut_marker="<!-- ====== SLIDE 2",
    close_tags="\n</div>\n</body>\n</html>\n",
    cjk_css=(".slide-title h1{font-family:'Fredoka One','Noto Sans SC',cursive}\n"
             ".slide-title .subtitle{font-family:'Quicksand','Noto Sans SC',sans-serif}"),
    replacements=[
        ("<h1>Daisy Days</h1>", "<h1>一起学英语语法</h1>"),
        ('<p class="subtitle">A cheerful presentation template for bright moments</p>',
         '<p class="subtitle">Let’s Learn English Grammar — 跟着课本，轻松又有趣 · June 2026</p>'),
    ],
    out_name="01-daisy-days.html",
)

# ---------- Capsule ----------
build(
    "capsule",
    cut_marker="<!-- SLIDE 2:",
    close_tags="\n</div>\n</body>\n</html>\n",
    cjk_css=(".slide-1 .main-title{font-family:'Bodoni Moda','Noto Serif SC',serif}\n"
             ".slide-1 .main-title .subtitle,.title-pill,.deco-pill{font-family:'Space Grotesk','Noto Sans SC',sans-serif}"),
    replacements=[
        ('">Concept</div>', '">时态 Tense</div>'),
        ('">Strategy</div>', '">句型 Syntax</div>'),
        ('">Vision</div>', '">Nouns</div>'),
        ('">Future</div>', '">词汇 Words</div>'),
        ('">Design</div>', '">Verbs</div>'),
        ('">Next</div>', '">Fun!</div>'),
        ('<div class="title-pill">Presentation Template</div>',
         '<div class="title-pill">Class Kickoff · 开课啦</div>'),
        ("      CAPSULE\n", "      英语语法\n"),
        ('<span class="subtitle">A Framework for Bold Ideas</span>',
         '<span class="subtitle">Let’s Learn English Grammar · June 2026</span>'),
    ],
    out_name="02-capsule.html",
)

# ---------- Sakura Chroma ----------
build(
    "sakura-chroma",
    cut_marker="<!-- 2. MANIFESTO",
    close_tags="\n  </div>\n</div>\n</body>\n</html>\n",
    cjk_css=(".s-cover .brand .b1,.s-cover .hero,.s-cover .lockup{font-family:'Big Shoulders Display','Noto Sans SC',sans-serif}\n"
             ".s-cover .brand .b2,.s-cover .spec,.s-cover .cfooter .made{font-family:'Albert Sans','Noto Sans SC',sans-serif}"),
    replacements=[
        ('<div class="b1">tape<br/>garden</div>', '<div class="b1">grammar<br/>garden</div>'),
        ('<div class="b2">CATALOGUE NO. 7</div>', '<div class="b2">英语语法课堂 · LESSON 01</div>'),
        ('<div class="hero">T-26</div>', '<div class="hero">G-1</div>'),
        ('<div class="lockup">SUPERCATALOG</div>', '<div class="lockup">开课啦</div>'),
        ('<span>COLOR</span>', '<span>时态 TENSE</span>'),
        ('<span>LO-FI</span>', '<span>句型 SYNTAX</span>'),
        ('<span>STEREO</span>', '<span>词汇 WORDS</span>'),
        ('<span>LP</span>', '<span>课本 TEXTBOOK</span>'),
        ('<span class="jp caption">限定版</span>made in matsumoto',
         '<span class="jp caption">第一课</span>english grammar class'),
    ],
    out_name="03-sakura-chroma.html",
)

print("done")
