#!/usr/bin/env python3
"""Rebuild sitemap.xml from every indexable HTML page in the repository.

Keeps existing <lastmod> values, adds pages that are live but missing,
and drops pages that are noindex, redirect stubs, or canonicalised elsewhere.
Usage: python3 scripts/rebuild_sitemap.py https://example.com [--check]
"""
import os, re, sys, datetime, pathlib

SKIP_DIRS = {".git", "assets", "scripts", "tests", "content", "templates", "node_modules", "images", "supabase", "member", "membership", "account", "my-learning"}
# Off-topic for a gold signal brand: kept live, kept out of the sitemap until the owner decides (report 17/12, item 9).
EXCLUDE = re.compile(r"/(crypto/|learn/crypto/|markets/crypto[^/]*/|quizzes/crypto[^/]*/|analysis/members/)|/learn/lessons/(altcoins|bitcoin|blockchains|crypto|digital-signatures|ethereum|hashing|mining|nfts|onchain|wallet-security)")
SKIP_FILES = re.compile(r"^(google[0-9a-f]+\.html|404\.html|index-improved\.html|fb-cover-loader\.html)$")

def url_for(rel, base):
    rel = rel.replace(os.sep, "/")
    if rel == "index.html":
        return base + "/"
    if rel.endswith("/index.html"):
        return base + "/" + rel[: -len("index.html")]
    return base + "/" + rel

def indexable(html, url):
    head = html[:20000].lower()
    if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', head):
        return False
    if re.search(r'<meta[^>]+http-equiv=["\']refresh', head):
        return False
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', html[:20000], re.I)
    if m and m.group(1).rstrip("/") != url.rstrip("/"):
        return False
    return True

def main():
    base = sys.argv[1].rstrip("/")
    check = "--check" in sys.argv
    root = pathlib.Path(".")
    old = {}
    if (root / "sitemap.xml").exists():
        for loc, lm in re.findall(r"<loc>([^<]+)</loc>\s*(?:<lastmod>([^<]+)</lastmod>)?", (root / "sitemap.xml").read_text()):
            old[loc] = lm
    today = datetime.date.today().isoformat()
    urls = {}
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
        for f in sorted(files):
            if not f.endswith(".html") or SKIP_FILES.match(f):
                continue
            rel = os.path.relpath(os.path.join(dirpath, f), root)
            url = url_for(rel, base)
            html = open(os.path.join(dirpath, f), encoding="utf-8", errors="replace").read()
            if indexable(html, url) and not EXCLUDE.search(url):
                urls[url] = old.get(url) or today
    added = sorted(set(urls) - set(old))
    removed = sorted(set(old) - set(urls))
    print(f"pages: {len(urls)}  added: {len(added)}  removed: {len(removed)}")
    for u in added: print("  + " + u)
    for u in removed: print("  - " + u)
    if check:
        return
    order = sorted(urls, key=lambda u: (u != base + "/", u))
    body = "\n".join(f"  <url><loc>{u}</loc><lastmod>{urls[u]}</lastmod></url>" for u in order)
    (root / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n")

if __name__ == "__main__":
    main()
