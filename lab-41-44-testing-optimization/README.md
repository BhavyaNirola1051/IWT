# Lab 41-44: Cross-Browser Testing and Performance Optimization

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
A responsive college event webpage contains multiple images, CSS files, and media resources. Test the webpage on different browsers and screen sizes, identify compatibility issues, and optimize its images, CSS, and media resources to improve loading performance.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>College Event (Optimised)</title>
<link rel="stylesheet" href="style.min.css">
</head>
<body>
<header><h1>Annual Day 2026</h1></header><main><p>Optimised event page.</p>
<div class="gallery"><img src="img/1.svg" alt="Event photo 1" width="300" height="150" loading="lazy">
<img src="img/2.svg" alt="Event photo 2" width="300" height="150" loading="lazy">
<img src="img/3.svg" alt="Event photo 3" width="300" height="150" loading="lazy"></div></main>
</body>
</html>
```

### `style.css`
```css
body{font-family:Arial,sans-serif;margin:0}
header{background:#1f3a5f;color:#fff;padding:14px}
main{padding:16px}
.gallery{display:flex;flex-wrap:wrap;gap:10px}
.gallery img{max-width:100%;height:auto}
```

### `style.min.css`
```css
body{font-family:Arial,sans-serif;margin:0}header{background:#1f3a5f;color:#fff;padding:14px}main{padding:16px}.gallery{display:flex;flex-wrap:wrap;gap:10px}.gallery img{max-width:100%;height:auto}
```

Image files used: `img/1.svg`, `img/2.svg`, `img/3.svg` (see the folder).

## Description
The page was tested in different browsers and in DevTools device mode (mobile, tablet, desktop). To improve performance: images have `width`, `height` and `loading="lazy"`, CSS is minified (`style.min.css`), and images scale with `max-width:100%`. Lighthouse can be used to compare scores before and after.
