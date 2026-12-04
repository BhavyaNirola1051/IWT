# Lab 27-28: Responsive Food Menu with Flexbox

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Develop a responsive food menu or product catalogue using CSS Flexbox for alignment, spacing, direction, wrapping, and sizing.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Food Menu</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Campus Cafe Menu</h1></header>
<main><div class="menu">
<div class="item"><h3>Veg Burger</h3><p>Rs. 80</p></div><div class="item"><h3>Paneer Wrap</h3><p>Rs. 90</p></div>
<div class="item"><h3>Masala Dosa</h3><p>Rs. 70</p></div><div class="item"><h3>Cold Coffee</h3><p>Rs. 60</p></div>
<div class="item"><h3>French Fries</h3><p>Rs. 50</p></div><div class="item"><h3>Pasta</h3><p>Rs. 100</p></div></div></main>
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
.menu{display:flex;flex-wrap:wrap;gap:16px;justify-content:center}.item{flex:1 1 220px;max-width:300px;background:#fff7e6;border:2px solid #f0a020;border-radius:10px;padding:14px;text-align:center}header{text-align:center}@media(max-width:500px){.menu{flex-direction:column;align-items:stretch}}
```

## Description
Flexbox arranges items in a row. `display:flex` starts it, `flex-wrap:wrap` moves items to the next line, `gap` gives spacing, `justify-content` aligns horizontally and `flex:1 1 220px` lets items grow and shrink. On small screens a media query changes the direction to a column.
