# Lab 31-32: Pseudo-classes and Pseudo-elements

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Develop any webpage with pseudo-classes and pseudo-elements. Use ::before and ::after to insert decorative or functional content without modifying HTML.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pseudo Demo</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<h1>Pseudo-classes and Pseudo-elements</h1>
<p class="intro">The first letter and first line of this paragraph are styled with pseudo-elements. Select the text to see ::selection.</p>
<ul class="list"><li>First child</li><li>Second child</li><li>Third child</li><li>Fourth child</li></ul>
<a class="btn" href="#">Hover me</a> <input type="text" placeholder="Focus me">
<p class="quote">Pseudo-elements add content from CSS</p>
</body>
</html>
```

### `style.css`
```css
.intro::first-letter{font-size:2.5rem;color:crimson;float:left;margin-right:6px}.intro::first-line{font-weight:bold}::selection{background:#ffe08a}.list li:first-child{color:green}.list li:nth-child(even){background:#eef3fb}.list li:last-child{font-weight:bold}.btn{padding:8px 14px;background:#2a6fdb;color:#fff;text-decoration:none}.btn:hover{background:#c0392b}input:focus{outline:3px solid #2a6fdb}.quote::before{content:'\201C ';color:#2a6fdb;font-size:1.5rem}.quote::after{content:' \201D';color:#2a6fdb;font-size:1.5rem}
```

## Description
Pseudo-classes style a state or position (`:hover`, `:focus`, `:first-child`, `:nth-child(even)`, `:last-child`). Pseudo-elements style a part of an element (`::first-letter`, `::first-line`, `::selection`) or add content (`::before` and `::after` with the `content` property) without changing the HTML.
