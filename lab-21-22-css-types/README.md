# Lab 21-22: Inline, Internal and External CSS

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Create a webpage and style it using inline, internal, and external CSS, demonstrating selectors, colors, units, typography, and basic text styling.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CSS Types</title>
<link rel="stylesheet" href="style.css">
<style>

.internal{color:#0a7d3b;font-size:1.2em;background:rgb(230,245,235);padding:8px}
</style>
</head>
<body>
<h1 style="color:crimson;text-align:center">1. Inline CSS heading</h1>
<p class="internal">2. Internal CSS paragraph (defined in the style tag).</p>
<p class="external">3. External CSS paragraph (defined in style.css).</p>
<p class="units">Units demo: 2rem font, 50% width, 20px padding.</p>
</body>
</html>
```

### `style.css`
```css
body{font-family:Georgia,serif;margin:20px;background:hsl(210,40%,97%)}
.external{color:#1f3a5f;font-weight:bold;text-transform:uppercase;letter-spacing:2px;text-decoration:underline}
.units{font-size:2rem;width:50%;padding:20px;border:2px dashed #888;line-height:1.5}
```

## Description
CSS can be added in three ways. Inline CSS uses the `style` attribute on one element. Internal CSS uses a `<style>` tag in the head. External CSS uses a separate `style.css` linked with `<link>`. The page also shows colours (name, hex, rgb, hsl), units (`px`, `em`, `rem`, `%`) and text styling.
