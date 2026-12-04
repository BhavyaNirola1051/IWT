# Lab 03-04: Personal Profile Page (HTML5 Structure)

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Create a basic HTML5 webpage for a personal profile demonstrating the HTML5 document structure, headings, paragraphs, text formatting, comments, and hyperlinks.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>My Profile</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<!-- Header section: name and tagline -->
<header><h1>Bhavya Nirola</h1><p>B.E. CSE Student, Chitkara University</p></header>
<main>
<h2>About Me</h2>
<p>I am a <b>first-year</b> Computer Science student who loves <i>web development</i> and <u>problem solving</u>.</p>
<h2>Education</h2>
<h3>Current</h3><p>B.E. Computer Science &amp; Engineering, <mark>2026-2030</mark></p>
<h2>Formatting Examples</h2>
<p>Water is H<sub>2</sub>O and area is measured in m<sup>2</sup>. <del>Old text</del> <ins>New text</ins></p>
<h2>Links</h2>
<p><a href="https://www.chitkara.edu.in" target="_blank">Visit my university</a> |
<a href="#top">Back to top</a> | <a href="mailto:you@example.com">Email me</a></p>
<!-- End of main content -->
</main><footer><p>Roll No. 2610991051</p></footer>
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
This is a basic HTML5 page. It uses the `<!DOCTYPE html>` declaration, `html`, `head` and `body` tags, headings `h1`-`h3`, paragraphs, formatting tags (`b`, `i`, `u`, `mark`, `sub`, `sup`, `del`, `ins`), HTML comments, and hyperlinks (external, internal `#top` and `mailto`).
