# Lab 11-12: Student Registration Form

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
A college wants to collect student information through an online registration portal. Create an HTML5 form using text fields, password fields, radio buttons, checkboxes, dropdown lists, text areas, and buttons.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Student Registration</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Online Student Registration</h1></header><main>
<form action="#" method="post">
<fieldset><legend>Personal Details</legend>
<p><label>Full Name: <input type="text" name="name"></label></p>
<p><label>Password: <input type="password" name="pwd"></label></p>
<p>Gender: <label><input type="radio" name="g" value="M"> Male</label>
<label><input type="radio" name="g" value="F"> Female</label>
<label><input type="radio" name="g" value="O"> Other</label></p></fieldset>
<fieldset><legend>Academic Details</legend>
<p><label>Branch: <select name="branch"><option>CSE</option><option>ECE</option><option>ME</option></select></label></p>
<p>Interests: <label><input type="checkbox" name="i" value="web"> Web</label>
<label><input type="checkbox" name="i" value="ai"> AI</label>
<label><input type="checkbox" name="i" value="iot"> IoT</label></p>
<p><label>Address:<br><textarea name="addr" rows="4" cols="40"></textarea></label></p></fieldset>
<p><button type="submit">Register</button> <button type="reset">Reset</button></p>
</form></main>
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
The form groups inputs with `fieldset` and `legend`. It has a text field, a password field, radio buttons (one choice), checkboxes (many choices), a dropdown (`select`/`option`), a `textarea`, and submit and reset buttons. Each field has a `label`.
