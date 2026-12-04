# Lab 19-20: Accessible College Webpage

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Improve the college/student webpage by implementing semantic HTML elements, meaningful labels, alternative text for images, accessible form controls, keyboard-friendly navigation, and appropriate accessibility features to make the webpage usable by a wider range of users.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Accessible Portal</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header><h1>Accessible Student Portal</h1><nav aria-label="Main navigation"><a href="#main">Home</a><a href="#contact">Contact</a></nav></header>
<main id="main"><h2>Campus</h2>
<img src="campus.svg" alt="Illustration of the college campus with a blue background" width="400">
<h2 id="contact">Contact Form</h2>
<form aria-labelledby="contact">
<p><label for="nm">Full name</label><br><input id="nm" name="nm" type="text" required aria-required="true"></p>
<p><label for="em">Email address</label><br><input id="em" name="em" type="email" required aria-describedby="eh"><br><small id="eh">We will never share your email.</small></p>
<p><label for="ms">Message</label><br><textarea id="ms" rows="3" cols="40"></textarea></p>
<button type="submit">Send message</button></form></main>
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
.skip{position:absolute;left:-999px}.skip:focus{left:8px;top:8px;background:#ff0;color:#000;padding:6px;z-index:9}a:focus,button:focus,input:focus,textarea:focus{outline:3px solid #ffbf47;outline-offset:2px}body{font-size:1.05rem}
```

Image files used: `campus.svg` (see the folder).

## Description
Accessibility features: a skip link for keyboard users, `nav aria-label`, `label for` linked to input `id`, meaningful `alt` text, `aria-describedby` for help text, visible focus outlines and readable font size. These make the page usable with a keyboard and screen readers.
