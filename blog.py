"""Blog: renders blog/posts/*.md (status: published) to /blog/<slug>/, a /blog/ index and /blog/rss.xml.
Drafts live in blog/drafts/ (not committed, never rendered). Uses build.py's head/foot so pages match the site template."""
import datetime as dt, email.utils as eu, glob, html, json, os, re
import build as B
e = B.e; SITE = B.SITE; BRAND = B.BRAND
POSTS = os.path.join(B.ROOT, "blog", "posts")
CSS = ("<style>.post .meta{font-size:14px;color:var(--mut);margin:-12px 0 28px}.post code{font-size:.92em;padding:.1em .35em;border:1px solid var(--rule);"
       "border-radius:4px;background:var(--bg2);color:var(--ink)}.post ol,.post ul{padding-left:1.4em}.post strong{color:var(--ink)}"
       ".post h2{font-size:clamp(24px,3vw,32px)}.post a{overflow-wrap:anywhere}.bloglist{list-style:none;padding:0}.bloglist li{margin:0 0 24px}"
       ".bloglist a{font-size:22px;font-weight:700}"
       ".post blockquote{position:relative;margin:24px 0 30px;padding:18px 20px;background:var(--paper);border:var(--line);border-radius:22px;box-shadow:5px 5px 0 var(--ink)}"
       ".post blockquote p{margin:0;font-size:19px;font-weight:500;white-space:pre-wrap;overflow-wrap:anywhere}.post blockquote cite{display:block;margin:10px 0 0;font-style:normal;font-size:14px;color:var(--mut)}"
       ".post .lead-img img{display:block;width:100%;height:auto;border:var(--line);border-radius:18px;box-shadow:var(--shadow);background:var(--paper)}</style>")
FEED = f'<link rel="alternate" type="application/rss+xml" title="{BRAND} blog" href="/blog/rss.xml">'

def parse(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    fm = {}
    for ln in m.group(1).splitlines():
        k, _, v = ln.partition(":"); v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] == '"': v = v[1:-1].replace('\\"', '"')
        fm[k.strip()] = v
    fm["body"] = m.group(2); fm.setdefault("slug", re.sub(r"^\d{4}-\d\d-\d\d-", "", os.path.basename(path)[:-3]))
    return fm

def inline(s):
    codes = []
    def keep(m): codes.append(f"<code>{e(m.group(1))}</code>"); return f"\x00{len(codes)-1}\x00"
    s = re.sub(r"`([^`]+)`", keep, s)
    s = e(s, quote=False)
    def link(m):
        u = html.unescape(m.group(2)); ext = re.match(r"https?://", u) and not u.startswith(SITE)
        rel = ' rel="noopener"' if ext else ""
        return f'<a href="{e(u)}"{rel}>{m.group(1)}</a>'
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], s)

def md(text):
    out, para, lst = [], [], None
    def flush():
        nonlocal lst
        if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para.clear()
        if lst: out.append(f"</{lst}>"); lst = None
    fence = None
    for ln in text.splitlines():
        s = ln.strip()
        if fence is not None:  # fenced block: copyable prompt text, kept verbatim
            if s.startswith("```"): out.append('<pre class="prompt" tabindex="0"><code>' + e("\n".join(fence), quote=False) + "</code></pre>"); fence = None
            else: fence.append(ln.rstrip())
            continue
        if s.startswith("```"): flush(); fence = []; continue
        h = re.match(r"(#{1,6})\s+(.*)", s); ul = re.match(r"[-*]\s+(.*)", s); ol = re.match(r"\d+\.\s+(.*)", s)
        bq = re.match(r">\s?(.*)", s)
        if not s: flush()
        elif bq:
            flush(); q = bq.group(1); body, _, cite = q.partition(" ~ ")
            out.append("<blockquote><p>" + inline(body) + "</p>" + (f"<cite>{inline(cite)}</cite>" if cite else "") + "</blockquote>")
        elif h: flush(); n = max(2, len(h.group(1))); out.append(f"<h{n}>{inline(h.group(2))}</h{n}>")
        elif ul or ol:
            tag = "ul" if ul else "ol"
            if para: flush()
            if lst != tag:
                if lst: out.append(f"</{lst}>")
                out.append(f"<{tag}>"); lst = tag
            out.append("<li>" + inline((ul or ol).group(1)) + "</li>")
        else:
            if lst: flush()
            para.append(s)
    flush(); return "\n".join(out)

PRE_CSS = ("<style>.post pre.prompt{margin:14px 0 26px;padding:16px 18px;background:var(--paper);border:var(--line);border-radius:14px;overflow-x:auto;"
           "white-space:pre-wrap;overflow-wrap:anywhere}.post pre.prompt code{display:block;padding:0;border:0!important;border-radius:0!important;background:none!important;font-size:15px;line-height:1.55;user-select:all}</style>")

def plain(h): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()

def faq_howto(body, title, kinds):
    """Optional JSON-LD from the post body: FAQPage (## FAQ, ### question, answer paragraphs) and HowTo (### N. step + first paragraph) when schema: lists them."""
    out = []; secs = re.split(r"(?m)^##\s+", body)
    for sec in secs[1:]:
        head, _, rest = sec.partition("\n")
        items = []
        for chunk in re.split(r"(?m)^###\s+", rest)[1:]:
            q, _, a = chunk.partition("\n"); items.append((q.strip(), a))
        if "faq" in kinds and head.strip().lower() == "faq" and items:
            out.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(md(a))}} for q, a in items]})
        if "howto" in kinds and re.search(r"\b\d+\s+prompts", head.strip(), re.I) and items:
            steps = []
            for q, a in items:
                parts = a.split("```"); step = plain(md(parts[0]))
                if len(parts) > 1: step += " Prompt: " + " ".join(parts[1].split())
                steps.append({"@type": "HowToStep", "position": len(steps) + 1, "name": re.sub(r"^\d+\.\s*", "", q), "text": step})
            out.append({"@type": "HowTo", "name": title, "step": steps})
    return out

def posts():
    ps = [parse(p) for p in sorted(glob.glob(os.path.join(POSTS, "*.md")))]
    return sorted([p for p in ps if p.get("status") == "published"], key=lambda p: p["date"], reverse=True)

def nice(d): return dt.date.fromisoformat(d).strftime("%b %d, %Y").replace(" 0", " ")

def page(title, desc, path, extra, main, year, og_type="website"):
    h = B.head(title, desc, path, "/", CSS + FEED + extra).replace('<meta property="og:type" content="website">', f'<meta property="og:type" content="{og_type}">', 1)
    h += main + B.foot(year, "/") + "</body></html>"
    if B.SEO2:
        import seo2; return seo2.common(h)
    return h

def write(DIST, rel, s):
    p = os.path.join(DIST, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(s)

def apply(DIST, t):
    ps = posts(); year = t.year
    if not ps: print("[blog] no published posts"); return
    org = {"@type": "Organization", "name": BRAND, "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + B.OG_DEFAULT}}
    for p in ps:
        path = f"/blog/{p['slug']}/"; url = SITE + path
        title = p.get("seo_title") or B.seo_title(p["title"]); desc = p.get("seo_description") or p["description"]
        mod = p.get("modified") or p["date"]
        j = {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "headline": title, "name": p["title"], "description": desc, "datePublished": p["date"], "dateModified": mod,
             "author": org, "publisher": org, "image": SITE + B.OG_DEFAULT, "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "url": url,
             **({"keywords": [k.strip() for k in p["keywords"].split(",")]} if p.get("keywords") else {})},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"}, {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]}]}
        kinds = {k.strip() for k in p.get("schema", "").split(",") if k.strip()}
        if kinds: j["@graph"][1:1] = faq_howto(p["body"], p["title"], kinds)
        img = p.get("image")  # optional per-post share card (news posts); falls back to the default share image
        if img:
            j["@graph"][0]["image"] = SITE + img
        extra = B.ld(j) + f'<meta property="article:published_time" content="{p["date"]}"><meta property="article:modified_time" content="{mod}">'
        main = (f'<main class="prose post"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/blog/">Blog</a> / <span aria-current="page">Post</span></nav>'
                f'<article>{B.peek_h1(e(p["title"]), B.SPECIALIST_BOT)}<p class="meta"><time class="vh" datetime="{p["date"]}"></time>{BRAND}</p>\n'
                + (f'<figure class="lead-img"><img src="{e(img)}" alt="{e(p.get("image_alt") or p["title"])}" width="1200" height="630"></figure>\n' if img else "")
                + f'{md(p["body"])}\n</article></main>')
        if "<pre " in main: extra += PRE_CSS
        h = page(title, desc, path, extra, main, year, "article")
        if img:
            h = h.replace(f'content="{SITE}{B.OG_DEFAULT}"', f'content="{SITE}{img}"')
            # the per-post card gets its own alt text (the site default alt describes the default image)
            h = h.replace(f'<meta property="og:image:alt" content="{e(B.OG_ALT)}">', f'<meta property="og:image:alt" content="{e(p.get("image_alt") or p["title"])}">', 1)
        write(DIST, f"blog/{p['slug']}/index.html", h)
    desc = f"Guides I write, including a Claude Code guide, plus daily Grok Bot news posts checked by an automated gate."
    lis = "".join(f'<li><a href="/blog/{p["slug"]}/">{e(p["title"])}</a><p class="dim"><time class="vh" datetime="{p["date"]}"></time>{e(p["description"])}</p></li>' for p in ps)
    j = {"@context": "https://schema.org", "@graph": [{"@type": "Blog", "name": f"{BRAND} blog", "url": SITE + "/blog/", "description": desc,
         "blogPost": [{"@type": "BlogPosting", "headline": p.get("seo_title") or p["title"], "url": f"{SITE}/blog/{p['slug']}/", "datePublished": p["date"]} for p in ps]},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"}]}]}
    main = f'<main class="prose"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span aria-current="page">Blog</span></nav>{B.peek_h1(B.circ("Blog"), B.SPECIALIST_BOT)}<p class="dim">{e(desc)}</p><ul class="bloglist">{lis}</ul></main>'
    write(DIST, "blog/index.html", page(B.seo_title("Blog"), desc, "/blog/", B.ld(j), main, year))
    rfc = lambda d: eu.format_datetime(dt.datetime.fromisoformat(d + "T12:00:00+00:00"))
    items = "".join(f"<item><title>{e(p['title'])}</title><link>{SITE}/blog/{p['slug']}/</link><guid isPermaLink=\"true\">{SITE}/blog/{p['slug']}/</guid>"
                    f"<pubDate>{rfc(p['date'])}</pubDate><description>{e(p['description'])}</description></item>" for p in ps)
    write(DIST, "blog/rss.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>{BRAND} blog</title>'
          f'<link>{SITE}/blog/</link><description>{e(desc)}</description><language>en</language><atom:link href="{SITE}/blog/rss.xml" rel="self" type="application/rss+xml"/>'
          f'<lastBuildDate>{rfc(ps[0].get("modified") or ps[0]["date"])}</lastBuildDate>{items}</channel></rss>\n')
    # sitemap + llms.txt entries
    sp = os.path.join(DIST, "sitemap.xml"); s = open(sp).read()
    urls = [("/blog/", ps[0]["date"], "weekly")] + [(f"/blog/{p['slug']}/", p.get("modified") or p["date"], "monthly") for p in ps]
    s = s.replace("</urlset>", "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod><changefreq>{c}</changefreq></url>" for u, d, c in urls) + "</urlset>", 1)
    open(sp, "w").write(s)
    lp = os.path.join(DIST, "llms.txt")
    open(lp, "a").write("\n## Blog\n" + f"- [Blog]({SITE}/blog/)\n" + "".join(f"- [{p['title']}]({SITE}/blog/{p['slug']}/): {p['description']}\n" for p in ps))
    # one footer link to /blog/ on every page (before About), no layout change
    n = 0
    for root, _, fs in os.walk(DIST):
        for f in fs:
            if not f.endswith(".html"): continue
            fp = os.path.join(root, f); h = open(fp, encoding="utf-8").read()
            if 'href="/blog/">Blog</a>' in h.split("<footer", 1)[-1] or "<footer" not in h: continue
            ft = h.rfind("<footer"); tail = h[ft:]
            new = re.sub(r'(<a href="/?about(?:\.html)?">About</a>)', r'<a href="/blog/">Blog</a>\1', tail, 1)
            if new != tail: open(fp, "w", encoding="utf-8").write(h[:ft] + new); n += 1
    print(f"[blog] {len(ps)} post(s), footer link on {n} pages")
