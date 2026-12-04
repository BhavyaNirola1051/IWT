# Lab 33-34: Transforms, Transitions and Keyframe Animations

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Develop a website by applying CSS transforms, transitions, and keyframe animations to images, buttons, cards, and other interface elements.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Animations</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<h1>CSS Transforms and Animations</h1>
<div class="row"><img class="zoom" src="pic.svg" alt="Sample" width="200">
<button class="btn">Hover Button</button>
<div class="card">Flip-style Card</div><div class="ball"></div><div class="spin">&#9881;</div></div>
</body>
</html>
```

### `style.css`
```css
.row{display:flex;gap:30px;align-items:center;flex-wrap:wrap}.zoom{transition:transform .4s ease}.zoom:hover{transform:scale(1.2) rotate(5deg)}.btn{padding:12px 20px;border:0;background:#2a6fdb;color:#fff;transition:background .3s,transform .3s}.btn:hover{background:#c0392b;transform:translateY(-4px)}.card{width:140px;height:90px;background:#ffd166;display:flex;align-items:center;justify-content:center;transition:transform .5s}.card:hover{transform:skewX(-10deg) scale(1.1)}.ball{width:40px;height:40px;border-radius:50%;background:crimson;animation:bounce 1s infinite alternate}@keyframes bounce{from{transform:translateY(0)}to{transform:translateY(-60px)}}.spin{font-size:3rem;animation:spin 3s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}
```

Image files used: `pic.svg` (see the folder).

## Description
`transform` moves, rotates, scales or skews an element. `transition` animates the change smoothly when you hover. `@keyframes` with `animation` makes continuous effects such as the bouncing ball and the spinning gear.
