# Lab 29-30: Responsive News Portal (Media Queries)

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
A news portal needs to work across mobile phones, tablets, and desktops. Create a responsive webpage using viewport units, relative units, breakpoints, and media queries.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Daily News</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Daily Campus News</h1></header>
<main class="grid"><article class="lead"><h2>Tech Fest Opens Today</h2><p>Hundreds of students joined the opening ceremony.</p></article>
<article><h3>Sports Day</h3><p>Finals on Friday.</p></article><article><h3>Placement Drive</h3><p>Top firms visiting campus.</p></article>
<article><h3>Library Hours</h3><p>Now open till 10 PM.</p></article><aside><h3>Trending</h3><ul><li>Hackathon</li><li>Exams</li></ul></aside></main>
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
.grid{display:grid;grid-template-columns:1fr;gap:1rem}article,aside{background:#eef3fb;padding:1rem;border-radius:8px}h1{font-size:5vw}@media(min-width:600px){.grid{grid-template-columns:1fr 1fr}.lead{grid-column:span 2}}@media(min-width:900px){.grid{grid-template-columns:2fr 1fr 1fr}h1{font-size:2rem}}
```

## Description
The viewport meta tag makes the page fit mobile screens. The layout uses relative units (`rem`, `vw`, `fr`) and CSS Grid. Media queries at 600px and 900px change the number of columns: 1 on mobile, 2 on tablet and 3 on desktop.
