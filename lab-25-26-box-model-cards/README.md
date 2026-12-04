# Lab 25-26: Product Card Layout (Box Model)

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Design a product/service card layout using margins, padding, borders, backgrounds, width, height, and the CSS box-sizing property.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Product Cards</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<h1 style="text-align:center">Our Services</h1>
<div class="card"><h2>Web Design</h2><p>Responsive, modern websites.</p><a href="#">Learn more</a></div>
<div class="card"><h2>Hosting</h2><p>Reliable static hosting.</p><a href="#">Learn more</a></div>
<div class="card"><h2>SEO</h2><p>Rank higher on search.</p><a href="#">Learn more</a></div>
</body>
</html>
```

### `style.css`
```css
*{box-sizing:border-box}body{background:#f2f4f8;text-align:center}.card{display:inline-block;vertical-align:top;width:260px;height:190px;margin:15px;padding:20px;border:3px solid #2a6fdb;border-radius:12px;background:#fff;box-shadow:0 4px 10px rgba(0,0,0,.15)}.card h2{margin-top:0;color:#1f3a5f}.card a{display:inline-block;margin-top:10px;padding:6px 14px;background:#2a6fdb;color:#fff;text-decoration:none;border-radius:4px}
```

## Description
The CSS box model has content, padding, border and margin. `box-sizing: border-box` makes the width include padding and border. The cards use fixed width and height, padding, a coloured border, rounded corners (`border-radius`), background and `box-shadow`.
