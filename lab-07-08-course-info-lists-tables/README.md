# Lab 07-08: Course Information Page (Lists, Tables, Navigation)

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Develop a course information webpage using ordered and unordered lists, nested lists, tables, hyperlinks, and navigation links.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Course Information</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Course Information</h1>
<nav><a href="#outcomes">Outcomes</a><a href="#units">Units</a><a href="#marks">Evaluation</a></nav></header>
<main>
<h2 id="outcomes">Course Outcomes</h2>
<ol><li>Explain Internet architecture and web protocols</li><li>Develop pages using HTML5</li><li>Design responsive pages with CSS3</li></ol>
<h2 id="units">Units</h2>
<ul><li>Web Basics<ul><li>Internet, DNS, HTTP</li><li>Hosting</li></ul></li>
<li>HTML5<ul><li>Semantic elements</li><li>Forms</li></ul></li>
<li>CSS3 and Bootstrap</li></ul>
<h2 id="marks">Evaluation</h2>
<table><caption>Continuous Assessment</caption>
<tr><th>Component</th><th>Syllabus</th><th>Weightage</th></tr>
<tr><td>CAT1</td><td>Lecture 1-7</td><td>25%</td></tr>
<tr><td>CAT2</td><td>Lecture 8-15</td><td>25%</td></tr>
<tr><td>CAT3</td><td>Lecture 16-23</td><td>25%</td></tr>
<tr><td>CAT4, CAT5</td><td colspan="2">Lecture 1-30</td></tr></table>
</main>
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
The page uses an ordered list (`ol`) for outcomes and nested unordered lists (`ul` inside `li`) for units. A table with `caption`, `th`, `td` and `colspan` shows the evaluation scheme. The `nav` links jump to sections using `id` anchors.
