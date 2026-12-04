# Lab 37-38: Student Portal using Bootstrap Components

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Build a student portal interface using Bootstrap Navbar, responsive navigation, forms, buttons, cards, and grid components.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Bootstrap Portal</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-dark bg-dark"><div class="container">
<a class="navbar-brand" href="#">Student Portal</a>
<button class="navbar-toggler" data-bs-toggle="collapse" data-bs-target="#nv"><span class="navbar-toggler-icon"></span></button>
<div id="nv" class="collapse navbar-collapse"><ul class="navbar-nav ms-auto"><li class="nav-item"><a class="nav-link active" href="#">Home</a></li><li class="nav-item"><a class="nav-link" href="#c">Courses</a></li><li class="nav-item"><a class="nav-link" href="#f">Login</a></li></ul></div></div></nav>
<div class="container my-4"><div class="row g-4" id="c">
<div class="col-md-4"><div class="card h-100"><div class="card-body"><h5 class="card-title">IWT</h5><p class="card-text">HTML, CSS, Bootstrap.</p><a href="#" class="btn btn-primary">Open</a></div></div></div>
<div class="col-md-4"><div class="card h-100"><div class="card-body"><h5 class="card-title">FCS</h5><p class="card-text">Computer fundamentals.</p><a href="#" class="btn btn-success">Open</a></div></div></div>
<div class="col-md-4"><div class="card h-100"><div class="card-body"><h5 class="card-title">SPC</h5><p class="card-text">C programming.</p><a href="#" class="btn btn-warning">Open</a></div></div></div></div>
<form id="f" class="mt-5 col-md-6"><h4>Login</h4><div class="mb-3"><label class="form-label">Email</label><input type="email" class="form-control"></div>
<div class="mb-3"><label class="form-label">Password</label><input type="password" class="form-control"></div><button class="btn btn-dark w-100">Sign in</button></form></div>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

## Description
The page uses a Bootstrap responsive `navbar` that collapses on mobile, `card` components in a grid, buttons (`btn btn-primary`) and a form using `form-control`. The Bootstrap JS bundle makes the navbar toggle work.
