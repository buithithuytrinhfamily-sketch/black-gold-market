#!/usr/bin/env python3
"""SEO tu dong cho blog tinh (21/12/2026, bang duyet nhom 2 cua chi Trinh).

Moi lan chay, voi MOI bai viet (trang co JSON-LD Article/BlogPosting):
  1. og:image:alt + twitter:image:alt = tieu de chia se (og:title).
  2. sameAs cho tac gia (kenh YouTube, Instagram, Telegram that).
  3. Dong "Last updated: <ngay>" hien duoi ten tac gia, lay tu dateModified
     (khong co thi lay datePublished).
  4. Cho Google hien anh lon (max-image-preview:large), bo qua trang da co the robots, vd noindex.
Va sinh file llms.txt (to gioi thieu web cho AI) tu sitemap.xml.

Chay duoc nhieu lan, khong nhan doi. Chi dung thu vien chuan.
Dung: python3 scripts/seo_tu_dong.py   (chay o goc repo)
"""
import html, json, os, re, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITES = {
    "blackgoldmarket.us": ("Black Gold Market", "Gold trading journal by Raphael. Protect. Master. Grow."),
    "rextradingsignal.com": ("REX Trading Signal", "Gold trading run like a business, written by Rex."),
}
SAMEAS = {
    "blackgoldmarket.us": ["https://www.youtube.com/@black.gold.market-v6z", "https://www.instagram.com/black.gold.market", "https://t.me/s/BLACK_GOLDMARKET"],
    "rextradingsignal.com": ["https://www.youtube.com/@REXTradingSignal1", "https://www.facebook.com/rextradingsignal", "https://t.me/s/REXTradingSignal"],
}
MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]

def domain():
    return open(os.path.join(ROOT, "CNAME")).read().strip()

def ld_dates(b):
    m = re.search(r'"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})', b) or re.search(r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})', b)
    return m.group(1) if m else None

def is_article(b):
    return re.search(r'"@type"\s*:\s*"(Article|BlogPosting|NewsArticle)"', b) is not None

def meta(b, prop):
    m = re.search(r'<meta[^>]+(?:property|name)="%s"[^>]+content="([^"]*)"' % re.escape(prop), b)
    return m.group(1) if m else None

def fix_page(path):
    b = open(path, encoding="utf-8").read()
    if not is_article(b):
        return False
    o = b
    if not re.search(r'<meta[^>]+name=["\']robots["\']', b):
        b = re.sub(r'(<meta name="viewport"[^>]*>)', r'\1\n<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">', b, count=1)
    title = meta(b, "og:title")
    if title and '<meta property="og:image" ' in b:
        b = re.sub(r'\n?<meta (?:property|name)="(?:og|twitter):image:alt"[^>]*>', "", b)
        tag = '\n<meta property="og:image:alt" content="%s">\n<meta name="twitter:image:alt" content="%s">' % (title, title)
        b = re.sub(r'(<meta property="og:image" [^>]*>)', lambda m: m.group(1) + tag, b, count=1)
    same = SAMEAS.get(DOM)
    if same:
        def add_same(m):
            if "sameAs" in m.group(0):
                return m.group(0)
            return m.group(1) + ', "sameAs": ' + json.dumps(same) + "}"
        b = re.sub(r'("author"\s*:\s*\{\s*"@type"\s*:\s*"Person"[^{}]*?)\}', add_same, b)
    d = ld_dates(b)
    if d and 'class="byline' in b:
        y, mo, da = d.split("-")
        txt = '<div class="updated" data-seo="updated">Last updated: <time datetime="%s">%d %s %s</time></div>' % (d, int(da), MONTHS[int(mo)-1], y)
        if 'data-seo="updated"' in b:
            b = re.sub(r'<div class="updated" data-seo="updated">.*?</div>', txt, b, count=1)
        else:
            i = b.find('class="byline')
            j = b.find("</div>", i)
            if j > 0:
                b = b[:j+6] + "\n " + txt + b[j+6:]
    if b != o:
        open(path, "w", encoding="utf-8").write(b)
        return True
    return False

def build_llms(dom):
    name, desc = SITES.get(dom, (dom, ""))
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    urls = re.findall(r"<loc>([^<]+)</loc>", sm)
    arts, pages = [], []
    for u in urls:
        rel = u.split(dom, 1)[-1].lstrip("/") or "index.html"
        if rel.endswith("/"):
            rel += "index.html"
        f = os.path.join(ROOT, rel)
        if not os.path.isfile(f):
            continue
        b = open(f, encoding="utf-8").read()
        t = meta(b, "og:title") or (re.search(r"<title>([^<]*)</title>", b) or [None, ""])[1]
        t = html.unescape(t).strip()
        dsc = html.unescape(meta(b, "description") or "").strip()
        line = "- [%s](%s)%s" % (t, u, (": " + dsc) if dsc else "")
        (arts if is_article(b) else pages).append(line)
    pages.sort(key=lambda l: "/official-channel/" not in l)  # trang kenh chinh thuc luon dung dau
    out = "# %s\n\n> %s Education only, not financial advice.\n\n## Key pages\n%s\n\n## Articles\n%s\n" % (
        name, desc, "\n".join(pages[:30]), "\n".join(arts))
    out = out.replace("\u2014", ",")
    p = os.path.join(ROOT, "llms.txt")
    old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
    if old != out:
        open(p, "w", encoding="utf-8").write(out)
        return True, len(arts)
    return False, len(arts)

DOM = None

if __name__ == "__main__":
    dom = domain()
    DOM = dom
    n = 0
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if not d.startswith(".") and d not in ("node_modules",)]
        for f in fn:
            if f.endswith(".html") and fix_page(os.path.join(dp, f)):
                n += 1
    ch, na = build_llms(dom)
    print("trang sua: %d | llms.txt %s, %d bai" % (n, "doi" if ch else "giu", na))
