# Lab 15-16: Online Course Page with Meta Tags, Favicon and SEO

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Prepare an online college course webpage using suitable meta tags, favicon, page title, semantic elements, headings, and basic SEO practices.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Web Technologies Course | Chitkara University</title>
<meta name="description" content="Learn HTML5, CSS3 and Bootstrap in the Introduction to Web Technologies course at Chitkara University.">
<meta name="keywords" content="HTML5, CSS3, Bootstrap, web technologies">
<meta name="author" content="Bhavya Nirola">
<meta name="robots" content="index, follow">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Introduction to Web Technologies</h1></header><main>
<article><h2>About the Course</h2><p>Learn HTML5, CSS3 and Bootstrap to build responsive websites.</p>
<img src="favicon.svg" alt="Course logo" width="80">
<h2>What You Will Learn</h2><ul><li>Semantic HTML5</li><li>Responsive CSS</li><li>Deployment</li></ul>
<p><a href="https://developer.mozilla.org/en-US/docs/Web">Read the MDN Web Docs</a></p></article></main>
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

Image files used: `favicon.svg` (see the folder).

## Description
The `title` and `meta` tags (description, keywords, author, robots, viewport) help search engines and mobile display. `link rel="icon"` adds the favicon. SEO practices used: one `h1`, semantic elements, `alt` text for images and clear link text.
