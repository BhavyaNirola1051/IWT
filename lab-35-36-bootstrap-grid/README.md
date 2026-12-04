# Lab 35-36: Page Layout using Bootstrap Grid and Utility Classes

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Develop a Web Page Layout using Bootstrap Grid System and Utility Classes.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Bootstrap Grid</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<div class="container-fluid bg-primary text-white text-center py-4"><h1>Bootstrap Grid Layout</h1></div>
<div class="container my-4"><div class="row g-3">
<div class="col-12 col-md-4"><div class="p-3 bg-light border rounded">Column 1 (full on mobile, 1/3 on md)</div></div>
<div class="col-12 col-md-4"><div class="p-3 bg-light border rounded">Column 2</div></div>
<div class="col-12 col-md-4"><div class="p-3 bg-light border rounded">Column 3</div></div></div>
<div class="row mt-3"><div class="col-lg-8 bg-warning p-3">Main content (col-lg-8)</div><div class="col-lg-4 bg-success text-white p-3">Sidebar (col-lg-4)</div></div>
<div class="d-flex justify-content-between align-items-center mt-4 p-3 shadow-sm"><span class="fw-bold">Utility flex row</span><span class="badge text-bg-dark">New</span></div></div>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

## Description
Bootstrap 5.3 is loaded from a CDN. The grid uses `container`, `row` and `col-12 col-md-4` classes (12 columns, responsive). Utility classes such as `p-3`, `bg-light`, `border`, `rounded`, `d-flex` and `text-white` style elements without writing CSS.
