# Lab 39-40: Debugging and Validating HTML/CSS

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
A college website has been developed using HTML5 and CSS3, but some elements are incorrectly aligned, links are not working, and the webpage contains HTML and CSS errors. Identify and correct the errors using Browser Developer Tools and validate the corrected HTML and CSS code.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>College Website</title>
<link rel="stylesheet" href="styles.css">
</head>
<body>
<h1>Welcome to Our College</h1>
<nav><a href="about.html">About</a> <a href="#contact">Contact</a></nav>
<img src="campus.svg" alt="College campus" width="400">
<p>Admissions are open <b>for 2026</b></p>
<ul><li>Engineering</li><li>Management</li></ul>
<div id="contact">Contact us at info@college.edu</div>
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

### `styles.css`
```css
body{font-family:Arial,sans-serif;margin:20px}
h1{color:#1f3a5f}
nav a{margin-right:12px}
```

### `about.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>About</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<h1>About the College</h1><p><a href="index.html">Home</a></p>
</body>
</html>
```

### `buggy.html`
```html
<!DOCTYPE html>
<html>
<head>
<title>College Website
<link rel="stylesheet" href="styles.css">
</head>
<body>
<h1>Welcome to Our College</h2>
<nav><a href="about.htm">About</a> <a href="#cantact">Contact</a></nav>
<img src="campus.jpg">
<p>Admissions are open <b>for 2026<p>
<ul><li>Engineering<li>Management</ul>
<div id="contact">Contact us at info@college.edu</div>
</body>
</html>
```

Image files used: `campus.svg` (see the folder).

## Description
`buggy.html` has errors and `index.html` is the corrected version. Errors found: unclosed `<title>`, missing `lang`/charset/viewport, `<h1>` closed with `</h2>`, wrong link `about.htm`, wrong anchor `#cantact`, missing image with no `alt`, unclosed `<b>`, `<p>` and `<li>` tags. Use DevTools (Console and Elements tabs) to find them and validate with validator.w3.org and jigsaw.w3.org/css-validator.
