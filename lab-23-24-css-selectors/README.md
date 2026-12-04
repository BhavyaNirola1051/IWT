# Lab 23-24: Student Profile with CSS Selectors

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Create a student profile webpage demonstrating element, class, ID, attribute, and combined selectors along with specificity and inheritance.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Student Profile Selectors</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<div id="profile"><h1>Student Profile</h1>
<p>Plain paragraph (element selector, inherits font).</p>
<p class="skill">Class selector: HTML5</p><p class="skill highlight">Class + class: CSS3</p>
<p id="unique">ID selector paragraph</p>
<p class="skill" id="winner">Specificity: ID beats class, so this is green.</p>
<a href="https://example.com">External link (attribute selector)</a><br><a href="#profile">Internal link</a>
<ul><li>Child selector item</li><li>Another item</li></ul></div>
</body>
</html>
```

### `style.css`
```css
#profile{font-family:Verdana;color:#333;max-width:600px;margin:20px auto}
p{margin:6px 0}
.skill{color:blue}
.skill.highlight{background:#fff3b0}
#unique{color:purple}
#winner{color:green}
a[href^="https"]{color:red}
#profile > ul > li{list-style:square}
h1,p#unique{text-decoration:underline}
```

## Description
Selectors used: element (`p`), class (`.skill`), ID (`#unique`), attribute (`a[href^="https"]`), child (`ul > li`), group (`h1, p`) and combined (`.skill.highlight`). Specificity decides which rule wins (ID is stronger than class, class is stronger than element). Properties like `font-family` and `color` are inherited from `#profile` by its children.
