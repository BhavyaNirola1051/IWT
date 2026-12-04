# Lab 17-18: Student Portal with UI/UX Principles

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Create a college/student portal webpage with a well-organized navigation menu, clearly structured content sections, buttons, forms, and feedback messages. Apply basic UI/UX principles to ensure that the interface is intuitive, consistent, and easy to navigate.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Student Portal</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Student Portal</h1><nav><a href="#home">Home</a><a href="#results">Results</a><a href="#feedback">Feedback</a></nav></header>
<main>
<section id="home"><h2>Welcome</h2><p>Check results, attendance and send feedback from one place.</p>
<a class="btn" href="#results">View Results</a></section>
<section id="results"><h2>Latest Result</h2><table><tr><th>Subject</th><th>Marks</th></tr><tr><td>IWT</td><td>22/25</td></tr><tr><td>FCS</td><td>21/25</td></tr></table></section>
<section id="feedback"><h2>Feedback</h2>
<div class="msg ok">Success: your last feedback was submitted.</div>
<div class="msg err">Error: please fill all required fields.</div>
<form><p><label>Message<br><textarea rows="3" cols="40" required></textarea></label></p><button class="btn">Send</button></form></section>
</main><footer><p>Bhavya Nirola, 2610991051</p></footer>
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
.btn{display:inline-block;background:#2a6fdb;color:#fff;border:0;padding:10px 18px;border-radius:6px;text-decoration:none;cursor:pointer}.btn:hover,.btn:focus{background:#1b4fa3;outline:3px solid #9cc2ff}.msg{padding:10px;border-radius:6px;margin:8px 0}.ok{background:#e3f6e8;border-left:5px solid #2e9d4f}.err{background:#fde8e8;border-left:5px solid #d33}section{margin-bottom:24px}nav a{padding:4px 8px}
```

## Description
The portal follows basic UI/UX rules: a consistent navigation bar, clear sections, buttons with hover and focus effects, and green (success) and red (error) feedback messages. The layout is simple and easy to read.
