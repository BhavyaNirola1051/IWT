# Lab 45-48: Deploying a Static Website on GitHub Pages

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Deploy a tested and optimized static website on GitHub Pages. Create and configure the repository, upload the required website files.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Deployed Site</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Deployed on GitHub Pages</h1></header><main><p>If you can read this on a github.io URL, deployment worked.</p></main>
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

## Description
GitHub Pages hosts static websites for free. Steps: create a public repository, upload the files (`git init`, `git add .`, `git commit -m "message"`, `git remote add origin <url>`, `git push -u origin main`), then open Settings > Pages, choose branch `main` and folder `/ (root)` and Save. The site is live at `https://<username>.github.io/<repository>/`.
