# Lab 49-52: Maintaining the Deployed Website

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Perform maintenance of the deployed website by updating webpage content, checking and correcting broken links, validating HTML and CSS, and verifying accessibility and responsive behavior across different screen sizes.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Maintenance Demo</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Maintenance Log</h1></header><main><h2>Updated Content</h2><p>Last updated: December 2026.</p>
<ul><li><a href="../lab-03-04-personal-profile/index.html">Profile page (working link)</a></li><li><a href="../lab-39-40-debug-validate/index.html">Debug page (working link)</a></li></ul></main>
</body>
</html>
```

### `style.css`
```css
body{font-family:Arial,sans-serif;margin:0;line-height:1.6;color:#222}
header,footer{background:#1f3a5f;color:#fff;padding:14px 24px}
nav a{color:#fff;margin-right:14px;text-decoration:none}
main{padding:20px 24px;max-width:960px;margin:auto}
table{border-collapse:collapse;width:100%}th,td{border:1px solid #888;padding:6px 10px;text-align:left}th{background:#e8eef7}
```

### `check_links.py`
```python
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
```

## Description
Maintenance means updating content, fixing broken links, validating HTML/CSS, and testing accessibility and responsiveness. `check_links.py` scans all HTML files and prints any broken local link or image path. After fixing, commit and push the changes to GitHub.
