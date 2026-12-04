"""Scan every .html file in the repo and report broken local links/images."""
import os, re, sys
root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
pat = re.compile(r'(?:href|src)="([^"#:?]+)(?:#[^"]*)?"')
bad = 0
for d, _, files in os.walk(root):
    for f in files:
        if f.endswith(".html"):
            p = os.path.join(d, f)
            for link in pat.findall(open(p, encoding="utf-8").read()):
                if link.startswith(("http", "mailto", "//")):
                    continue
                t = os.path.normpath(os.path.join(d, link))
                if not os.path.exists(t) and not (os.path.isdir(t) and os.path.exists(os.path.join(t, "index.html"))):
                    bad += 1
                    print("BROKEN:", os.path.relpath(p, root), "->", link)
print("Done. Broken links:", bad)
sys.exit(1 if bad else 0)
