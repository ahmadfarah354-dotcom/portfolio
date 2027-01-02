#!/usr/bin/env python3
"""Build the bilingual blog of abufarah.com from markdown.

Sources: _blog/<slug>.<lang>.md  (lang = en | ar), front matter + markdown.
Output:  blog/index.html, ar/blog/index.html and one page per post at the
         path given by the post's `slug` front matter.

Usage (from the repo root):  python3 _tools/blog.py
Add a post: drop two .md files in _blog/ (one per language, same <slug>),
put images in img/blog/, run the script, then add the URLs to sitemap.xml.
For fast pages add name.avif next to each name.webp, and name-800.avif (800px
wide) for images wider than 900px; the script links them when they exist.

The header, nav, contact block, footer and menu script are copied from an
existing case study page, so the blog always matches the rest of the site.
Folders starting with "_" are ignored by GitHub Pages, so the sources and
this script are not published.
"""
import html, json, re, struct, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://abufarah.com"
SHELL_SRC = {"en": "case-studies/bilingual-website-technical-seo/index.html",
             "ar": "ar/case-studies/bilingual-website-technical-seo/index.html"}
ARROW = '<svg class="arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h17M14 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'

T = {
    "en": dict(home="/", blog="/blog/", home_name="Home", blog_name="Blog", author="Ahmad Abu Farah",
               by="By", crumbs="Breadcrumb", locale="en_US", alt_locale="ar_JO",
               index_title="SEO Blog: Local SEO, Technical SEO and GEO in Jordan | Ahmad Abu Farah",
               index_desc="Practical SEO articles from Amman: Google Business Profile, technical SEO for bilingual sites, and visibility in AI search.",
               index_lead="Practical SEO articles from Amman: Google Business Profile, technical SEO for bilingual sites, and visibility in AI search.",
               index_label="Articles", read="Read the article", back="All articles",
               months=["January", "February", "March", "April", "May", "June", "July", "August",
                       "September", "October", "November", "December"], fmt="{d} {m} {y}",
               table_label="Table", toc="In this article", fonts=["/fonts/manrope-latin-var.woff2"]),
    "ar": dict(home="/ar/", blog="/ar/blog/", home_name="الرئيسية", blog_name="المدونة", author="أحمد أبو فرح",
               by="بقلم", crumbs="مسار التنقل", locale="ar_JO", alt_locale="en_US",
               index_title="مدونة SEO: المحلي والتقني والظهور في الذكاء الاصطناعي | أحمد أبو فرح",
               index_desc="مقالات SEO عملية من عمّان: ملف Google التجاري، SEO التقني للمواقع ثنائية اللغة، والظهور في نتائج الذكاء الاصطناعي.",
               index_lead="مقالات SEO عملية من عمّان: ملف Google التجاري، SEO التقني للمواقع ثنائية اللغة، والظهور في نتائج الذكاء الاصطناعي.",
               index_label="المقالات", read="اقرأ المقال", back="كل المقالات",
               months=["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس",
                       "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"], fmt="{d} {m} {y}",
               table_label="جدول", toc="في هذا المقال", fonts=["/fonts/manrope-latin-var.woff2", "/fonts/vazirmatn-arabic-var.woff2"]),
}
OTHER = {"en": "ar", "ar": "en"}
esc = lambda s: html.escape(s, quote=True)


def human_date(iso, lang):
    d = date.fromisoformat(iso)
    return T[lang]["fmt"].format(d=d.day, m=T[lang]["months"][d.month - 1], y=d.year)


def webp_size(p):
    b = p.read_bytes()[:40]
    kind = b[12:16]
    if kind == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    if kind == b"VP8 ":
        w, h = struct.unpack("<HH", b[26:30]); return w & 0x3FFF, h & 0x3FFF
    if kind == b"VP8L":
        n = int.from_bytes(b[21:25], "little"); return (n & 0x3FFF) + 1, ((n >> 14) & 0x3FFF) + 1
    raise ValueError(f"unknown webp {p}")


def img_size(src):
    p = ROOT / src.lstrip("/")
    if p.suffix == ".webp":
        return webp_size(p)
    raise ValueError(f"add a size reader for {src}")


def avif(src, img, w):
    """Wrap img in <picture> when lighter copies exist: name.avif (full size) and, where it is smaller, name-800.avif."""
    base = src.rsplit(".", 1)[0]
    if not (ROOT / (base.lstrip("/") + ".avif")).exists():
        return img
    if (ROOT / (base.lstrip("/") + "-800.avif")).exists():
        srcset = f'srcset="{base}-800.avif 800w, {base}.avif {w}w" sizes="(max-width: 800px) calc(100vw - 40px), 736px"'
    else:
        srcset = f'srcset="{base}.avif"'
    return f'<picture><source type="image/avif" {srcset}>{img}</picture>'


# ---------- markdown ----------
LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)")


def text_inline(s, lang):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r'<code dir="ltr">\1</code>', s)
    if lang == "ar":  # keep a leading +/- on the number's side in RTL text
        s = re.sub(r"(?<![\w.])([+\-−]\d[\d.,]*%?)", r'<bdi dir="ltr">\1</bdi>', s)
    return s


def link_tag(text, url, lang):
    if url.startswith(SITE + "/"):
        url = url[len(SITE):]  # internal: root-relative, same tab
    attrs = f'href="{esc(url)}"'
    if re.match(r"https?://", url):
        attrs += ' target="_blank" rel="noopener"'
    return f"<a {attrs}>{text_inline(text, lang)}</a>"


def inline(s, lang):
    out, pos = [], 0
    for m in LINK.finditer(s):
        out.append(text_inline(s[pos:m.start()], lang))
        out.append(link_tag(m.group(2), m.group(3), lang))
        pos = m.end()
    out.append(text_inline(s[pos:], lang))
    return "".join(out)


def md_to_html(md, lang):
    lines = md.strip("\n").split("\n")
    out, i, h1 = [], 0, None
    para = []

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para), lang)}</p>"); para.clear()

    while i < len(lines):
        ln = lines[i]
        st = ln.strip()
        if not st:
            flush(); i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)$", st)
        if m:
            flush(); lvl = len(m.group(1))
            if lvl == 1:
                if h1 is not None: sys.exit("more than one H1 in markdown")
                h1 = m.group(2); out.append("<!--H1-->")
            else:
                out.append(f"<h{lvl}>{inline(m.group(2), lang)}</h{lvl}>")
            i += 1; continue
        m = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", st)
        if m:
            flush(); alt, src = m.groups(); w, h = img_size(src)
            i += 1; j = i
            while j < len(lines) and not lines[j].strip(): j += 1
            cap = ""
            if j < len(lines) and re.fullmatch(r"\*[^*\s].*[^*\s]\*", lines[j].strip()):
                cap = f"<figcaption>{inline(lines[j].strip()[1:-1], lang)}</figcaption>"; i = j + 1
            cls = "post-img wide" if w > h else "post-img"
            # an image above the first heading is on screen at once: load it first, the rest when scrolled to
            top = not any(x.startswith(("<h2", "<figure")) for x in out)
            load = 'fetchpriority="high"' if top else 'loading="lazy" decoding="async"'
            img = f'<img src="{esc(src)}" alt="{esc(alt)}" width="{w}" height="{h}" {load}>'
            out.append(f'<figure class="{cls}">{avif(src, img, w)}{cap}</figure>')
            continue
        if st.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(re.fullmatch(r":?-{3,}:?", c) for c in r)]
            t = ['<div class="post-table" role="region" tabindex="0" aria-label="' + esc(head[0]) + '"><table>',
                 "<thead><tr>" + "".join(f'<th scope="col">{inline(c, lang)}</th>' for c in head) + "</tr></thead><tbody>"]
            for r in body:
                t.append("<tr>" + "".join((f'<th scope="row">{inline(c, lang)}</th>' if k == 0 else ('<td class="pos">' if re.fullmatch(r"\+[\d.]+%", c) else "<td>") + f"{inline(c, lang)}</td>") for k, c in enumerate(r)) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t)); continue
        if re.match(r"^[-*]\s+", st) or re.match(r"^\d+\.\s+", st):
            flush(); ordered = bool(re.match(r"^\d+\.", st)); items = []
            pat = r"^\d+\.\s+" if ordered else r"^[-*]\s+"
            while i < len(lines) and re.match(pat, lines[i].strip()):
                items.append(re.sub(pat, "", lines[i].strip())); i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x, lang)}</li>" for x in items) + f"</{tag}>"); continue
        para.append(st); i += 1
    flush()
    if h1 is None: sys.exit("markdown has no H1")
    return h1, "\n".join(out)


def parse(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m: sys.exit(f"{path}: no front matter")
    fm = {}
    for ln in m.group(1).split("\n"):
        if ":" in ln:
            k, v = ln.split(":", 1); v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] == '"': v = v[1:-1]
            fm[k.strip()] = v
    for k in ("lang", "slug", "title_tag", "meta_description", "h1", "date_published", "date_modified", "og_image", "excerpt"):
        if k not in fm: sys.exit(f"{path}: front matter missing {k}")
    h1, body = md_to_html(m.group(2), fm["lang"])
    if h1 != fm["h1"]:
        sys.exit(f"{path}: markdown H1 differs from front matter h1")
    fm["body"], fm["src"] = body, path
    return fm


# ---------- page shell ----------
def shell(lang):
    s = (ROOT / SHELL_SRC[lang]).read_text(encoding="utf-8")
    grab = lambda pat: re.search(pat, s, re.S).group(0)
    return dict(
        skip=grab(r'<a class="skip"[^>]*>.*?</a>'),
        header=grab(r'<header class="top">.*?</header>').replace(' aria-current="page"', ""),
        contact=grab(r'<section class="contact".*?</section>'),
        footer=grab(r'<footer class="foot">.*?</footer>'),
        script=grab(r"<script>\n\(function\(\)\{var b=.*?</script>"),
        gtag=grab(r"<!-- Google tag \(gtag\.js\) -->.*?</script>"),
    )


def set_lang_links(sh, lang, other_url):
    o = OTHER[lang]
    hdr = re.sub(r'(<a class="lang" href=")[^"]*', r"\g<1>" + other_url, sh["header"])
    ftr = re.sub(r'<a href="[^"]*"( hreflang="' + o + '")', f'<a href="{other_url}"\\1', sh["footer"])
    return hdr, ftr


def mark_blog_current(hdr, lang):
    return hdr.replace(f'<a href="{T[lang]["blog"]}">', f'<a href="{T[lang]["blog"]}" aria-current="page">', 1)


def head(lang, title, desc, url, en_url, ar_url, og_type, og_image, extra_meta, ld):
    t = T[lang]
    pre = "".join(f'<link rel="preload" href="{f}" as="font" type="font/woff2" crossorigin>\n' for f in t["fonts"])
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
{SH[lang]['gtag']}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="ar" href="{ar_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta name="theme-color" content="#1A1917">
<link rel="icon" href="/favicon.png" type="image/png" sizes="512x512">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/favicon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{og_image}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:locale:alternate" content="{t['alt_locale']}">
<meta property="og:site_name" content="{t['author']}">
{extra_meta}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_image}">
{''.join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>' + chr(10) for b in ld)}{pre}<link rel="stylesheet" href="/assets/site.css?v=15">\n<script src="/assets/site.js?v=5" defer></script>
</head>
<body>
"""


def tail(lang, footer):
    return f"""{SH[lang]['contact']}
</main>
{footer}
{SH[lang]['script']}
</body>
</html>
"""


def write(rel_url, content):
    p = ROOT / rel_url.strip("/") / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    print("wrote", "/" + str(p.relative_to(ROOT)))


def crumbs_html(lang, items):
    li = "".join(f'<li><a href="{u}">{esc(n)}</a></li>' if u else f'<li aria-current="page">{esc(n)}</li>' for n, u in items)
    return f'<nav class="crumbs" aria-label="{T[lang]["crumbs"]}"><ol>{li}</ol></nav>'


def breadcrumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": n, "item": SITE + u}
                                for k, (n, u) in enumerate(items)]}


def check_schema(d, p, url):
    """Fail the build if a hand-written schema drifts from the page."""
    nodes = d.get("@graph", [d])
    raw = json.dumps(d)
    if "REPLACE" in raw: sys.exit(f"{p['src'].name}: schema still has a REPLACE placeholder")
    for n in nodes:
        if n.get("@type") == "BlogPosting":
            if n.get("url") != url or n.get("headline") != p["h1"]:
                sys.exit(f"{p['src'].name}: schema BlogPosting url/headline differs from page")
        if n.get("@type") == "Person" and n.get("@id") != SITE + "/#ahmad-farah":
            sys.exit(f"{p['src'].name}: Person @id must be {SITE}/#ahmad-farah")
        if n.get("@type") == "FAQPage":
            text = " ".join(html.unescape(re.sub(r"<[^>]+>", "", p["body"])).split())
            for q in n["mainEntity"]:
                if f'{q["name"]} {q["acceptedAnswer"]["text"]}' not in text:
                    sys.exit(f"{p['src'].name}: FAQ schema text not on page: {q['name']}")


def add_toc(body, lang):
    """Number the H2s (id="s1"...) and list them in a collapsible table of contents."""
    heads = []

    def mark(m):
        heads.append(re.sub(r"</?a[^>]*>", "", m.group(1)))
        return f'<h2 id="s{len(heads)}">{m.group(1)}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", mark, body)
    if len(heads) < 3: return body, ""
    li = "".join(f'<li><a href="#s{k + 1}">{h}</a></li>' for k, h in enumerate(heads))
    return body, f'<details class="toc"><summary>{T[lang]["toc"]}</summary><ol>{li}</ol></details>\n'


def build_post(p, pair):
    lang = p["lang"]; t = T[lang]
    url = SITE + p["slug"]
    en_url = SITE + (p["slug"] if lang == "en" else pair["slug"])
    ar_url = SITE + (p["slug"] if lang == "ar" else pair["slug"])
    other_rel = pair["slug"]
    og_image = SITE + p["og_image"]
    person = {"@type": "Person", "@id": SITE + "/#ahmad-farah", "name": "Ahmad Abu Farah", "url": SITE + t["home"]}
    posting = {"@context": "https://schema.org", "@type": "BlogPosting", "@id": url + "#article",
               "headline": p["h1"], "description": p["meta_description"], "inLanguage": lang,
               "datePublished": p["date_published"], "dateModified": p["date_modified"],
               "author": person, "publisher": person, "image": og_image,
               "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "url": url}
    crumb_name = p["title_tag"].split(":")[0].strip()
    bc = breadcrumb_ld([(t["home_name"], t["home"]), (t["blog_name"], t["blog"]), (p["h1"], p["slug"])])
    extra = (f'<meta property="article:published_time" content="{p["date_published"]}">\n'
             f'<meta property="article:modified_time" content="{p["date_modified"]}">\n'
             f'<meta property="article:author" content="{SITE + t["home"]}">\n')
    hdr, ftr = set_lang_links(SH[lang], lang, other_rel)
    hdr = mark_blog_current(hdr, lang)
    body = p["body"].replace(
        "<!--H1-->",
        f'<h1 id="post-h">{esc(p["h1"])}</h1>\n<p class="post-meta">{t["by"]} <a href="{t["home"]}about/">{t["author"]}</a>'
        f' · <time datetime="{p["date_published"]}">{human_date(p["date_published"], lang)}</time></p>\n<!--TOC-->')
    body, toc = add_toc(body, lang)
    ld = [posting, bc]
    if p.get("schema"):  # hand-written JSON-LD replaces the generated BlogPosting + BreadcrumbList
        ld = [json.loads((ROOT / p["schema"]).read_text(encoding="utf-8"))]
        check_schema(ld[0], p, url)
    page = head(lang, p["title_tag"], p["meta_description"], url, en_url, ar_url, "article", og_image, extra, ld)
    page += f"""{SH[lang]['skip']}
{hdr}
<main id="main">
<div class="wrap">
<article class="post page" aria-labelledby="post-h">{crumbs_html(lang, [(t['home_name'], t['home']), (t['blog_name'], t['blog']), (crumb_name, None)])}
<div class="post-body">
{body.replace("<!--TOC-->", toc.strip())}
</div>
<p class="post-back"><a class="link" href="{t['blog']}">{t['back']}{ARROW}</a></p>
</article>
</div>
""" + tail(lang, ftr)
    write(p["slug"], page)


def build_index(lang, posts):
    t = T[lang]; o = OTHER[lang]
    url = SITE + t["blog"]
    og_image = SITE + "/img/og-ahmad-farah.jpg"
    items = [(t["home_name"], t["home"]), (t["blog_name"], t["blog"])]
    blog_ld = {"@context": "https://schema.org", "@type": "Blog", "@id": url + "#blog", "url": url,
               "name": t["index_title"], "description": t["index_desc"], "inLanguage": lang,
               "author": {"@id": SITE + "/#ahmad-farah"},
               "blogPost": [{"@type": "BlogPosting", "headline": p["h1"], "url": SITE + p["slug"],
                             "datePublished": p["date_published"]} for p in posts]}
    hdr, ftr = set_lang_links(SH[lang], lang, T[o]["blog"])
    hdr = mark_blog_current(hdr, lang)
    cards = "".join(
        f'<li class="work post-card"><a href="{p["slug"]}"><span class="w-n label num" aria-hidden="true">{k + 1:02d}</span> '
        f'<span><time class="w-cat label" datetime="{p["date_published"]}">{human_date(p["date_published"], lang)}</time> '
        f'<h2>{esc(p["h1"])}</h2> <span class="excerpt">{text_inline(p["excerpt"], lang)}</span>'
        f'<span class="sr"> {t["read"]}</span></span>{ARROW}</a></li>'
        for k, p in enumerate(posts))
    page = head(lang, t["index_title"], t["index_desc"], url, SITE + T["en"]["blog"], SITE + T["ar"]["blog"],
                "website", og_image, "", [blog_ld, breadcrumb_ld(items)])
    page += f"""{SH[lang]['skip']}
{hdr}
<main id="main">
<section class="page-hero"><div class="wrap">
{crumbs_html(lang, [(t['home_name'], t['home']), (t['blog_name'], None)])}
<p class="label">{t['index_label']}</p>
<h1 class="display">{t['blog_name']}</h1>
<p class="lead">{esc(t['index_lead'])}</p>
</div></section>
<section class="sec" aria-label="{t['index_label']}"><div class="wrap">
<ol class="works posts">{cards}</ol>
</div></section>
""" + tail(lang, ftr)
    write(t["blog"], page)


SH = {}
if __name__ == "__main__":
    SH = {l: shell(l) for l in ("en", "ar")}
    posts = [parse(f) for f in sorted((ROOT / "_blog").glob("*.md"))]
    by_lang = {"en": [], "ar": []}
    for p in posts: by_lang[p["lang"]].append(p)
    for lang in by_lang:
        by_lang[lang].sort(key=lambda p: (p["date_published"], p["slug"]), reverse=True)
    key = lambda p: p["src"].name.rsplit(".", 2)[0]
    pairs = {(key(p), p["lang"]): p for p in posts}
    for p in posts:
        pair = pairs.get((key(p), OTHER[p["lang"]]))
        if not pair: sys.exit(f"{p['src'].name}: no {OTHER[p['lang']]} version")
        build_post(p, pair)
    for lang in ("en", "ar"):
        build_index(lang, by_lang[lang])
