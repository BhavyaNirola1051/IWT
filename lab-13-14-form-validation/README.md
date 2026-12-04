# Lab 13-14: Registration Form with HTML5 Validation

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Enhance the student registration form by implementing HTML5 validation using required, pattern, min, max, minlength, maxlength, email, and other appropriate attributes.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Validated Registration</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Registration (with Validation)</h1></header><main>
<form action="#" method="post">
<p><label>Name: <input type="text" name="n" required minlength="3" maxlength="40" pattern="[A-Za-z ]+" title="Letters and spaces only"></label></p>
<p><label>Email: <input type="email" name="e" required></label></p>
<p><label>Phone: <input type="tel" name="p" required pattern="[6-9][0-9]{9}" title="10-digit Indian mobile number"></label></p>
<p><label>Age: <input type="number" name="a" min="16" max="35" required></label></p>
<p><label>Date of Birth: <input type="date" name="d" max="2010-12-31" required></label></p>
<p><label>Password: <input type="password" name="pw" required minlength="8" maxlength="20"></label></p>
<p><label>Website: <input type="url" name="u" placeholder="https://"></label></p>
<p><button>Submit</button></p></form></main>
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

## Description
HTML5 validation checks input in the browser without JavaScript. `required` makes a field compulsory, `pattern` checks a regular expression, `minlength`/`maxlength` limit text length, `min`/`max` limit numbers, and `type="email"`, `tel`, `url`, `date` check the format. The form is not submitted until all rules are satisfied.
