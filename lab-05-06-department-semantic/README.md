# Lab 05-06: Department Webpage with Semantic Elements

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Build a department webpage using semantic HTML5 elements such as `<header>`, `<nav>`, `<section>`, `<article>`, `<aside>`, and `<footer>`.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Department of CSE</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Department of Computer Science &amp; Engineering</h1>
<nav><a href="#about">About</a><a href="#news">News</a><a href="#contact">Contact</a></nav></header>
<main style="display:flex;gap:20px;flex-wrap:wrap">
<div style="flex:3;min-width:280px">
<section id="about"><h2>About the Department</h2><p>The department offers B.E. programs with strong labs and industry projects.</p></section>
<section id="news"><h2>Latest News</h2>
<article><h3>Hackathon 2026</h3><p>Students built web apps in 24 hours.</p></article>
<article><h3>Guest Lecture</h3><p>An industry expert spoke on modern web technologies.</p></article></section></div>
<aside style="flex:1;min-width:200px;background:#eef3fb;padding:10px"><h2>Quick Links</h2><ul><li>Syllabus</li><li>Time Table</li><li>Faculty</li></ul></aside>
</main>
<footer id="contact"><p>&copy; 2026 Dept. of CSE | Bhavya Nirola, 2610991051</p></footer>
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
Semantic elements describe the meaning of each part of a page. `header` holds the title and `nav`, `section` and `article` group the content, `aside` holds side links, and `footer` holds the copyright. This helps search engines, screen readers and developers.
