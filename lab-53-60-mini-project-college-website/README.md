# Lab 53-60: Mini Project: Responsive College Website

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Develop and deploy a complete responsive website integrating HTML5, CSS3, Bootstrap, testing, optimization, and deployment techniques as a mini project.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Home | CITE College</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<nav class="navbar navbar-expand-md navbar-dark bg-dark"><div class="container"><a class="navbar-brand" href="index.html">CITE College</a><button class="navbar-toggler" data-bs-toggle="collapse" data-bs-target="#n"><span class="navbar-toggler-icon"></span></button><div id="n" class="collapse navbar-collapse"><ul class="navbar-nav ms-auto"><li class="nav-item"><a class="nav-link active" href="index.html">Home</a></li><li class="nav-item"><a class="nav-link" href="courses.html">Courses</a></li><li class="nav-item"><a class="nav-link" href="events.html">Events</a></li><li class="nav-item"><a class="nav-link" href="contact.html">Contact</a></li></ul></div></div></nav><header class="hero text-center"><div class="container"><h1>Welcome to CITE College</h1><p class="lead">Learn. Build. Deploy.</p><a href="courses.html" class="btn btn-warning btn-lg">Explore Courses</a></div></header><main class="container mt-4"><div class="row g-4"><div class="col-md-4"><div class="card h-100 hoverlift"><div class="card-body"><h5>Modern Labs</h5><p>Hands-on web technology labs.</p></div></div></div><div class="col-md-4"><div class="card h-100 hoverlift"><div class="card-body"><h5>Expert Faculty</h5><p>Industry-experienced teachers.</p></div></div></div><div class="col-md-4"><div class="card h-100 hoverlift"><div class="card-body"><h5>Placements</h5><p>Strong recruiter network.</p></div></div></div></div></main><footer class="bg-dark text-white text-center py-3 mt-5"><small>&copy; 2026 CITE College | Bhavya Nirola, 2610991051</small></footer><script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

### `css/style.css`
```css
.hero{background:linear-gradient(135deg,#1f3a5f,#2a6fdb);color:#fff;padding:80px 0}
.hoverlift{transition:transform .3s,box-shadow .3s}
.hoverlift:hover{transform:translateY(-6px);box-shadow:0 8px 18px rgba(0,0,0,.2)}
```

### `contact.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Contact | CITE College</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<nav class="navbar navbar-expand-md navbar-dark bg-dark"><div class="container"><a class="navbar-brand" href="index.html">CITE College</a><button class="navbar-toggler" data-bs-toggle="collapse" data-bs-target="#n"><span class="navbar-toggler-icon"></span></button><div id="n" class="collapse navbar-collapse"><ul class="navbar-nav ms-auto"><li class="nav-item"><a class="nav-link" href="index.html">Home</a></li><li class="nav-item"><a class="nav-link" href="courses.html">Courses</a></li><li class="nav-item"><a class="nav-link" href="events.html">Events</a></li><li class="nav-item"><a class="nav-link active" href="contact.html">Contact</a></li></ul></div></div></nav><main class="container mt-4 col-md-6"><h1>Contact Us</h1><form><div class="mb-3"><label class="form-label" for="a">Name</label><input id="a" class="form-control" required></div><div class="mb-3"><label class="form-label" for="b">Email</label><input id="b" type="email" class="form-control" required></div><div class="mb-3"><label class="form-label" for="c">Message</label><textarea id="c" class="form-control" rows="4" required></textarea></div><button class="btn btn-primary">Send</button></form></main><footer class="bg-dark text-white text-center py-3 mt-5"><small>&copy; 2026 CITE College | Bhavya Nirola, 2610991051</small></footer><script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

### `courses.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Courses | CITE College</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<nav class="navbar navbar-expand-md navbar-dark bg-dark"><div class="container"><a class="navbar-brand" href="index.html">CITE College</a><button class="navbar-toggler" data-bs-toggle="collapse" data-bs-target="#n"><span class="navbar-toggler-icon"></span></button><div id="n" class="collapse navbar-collapse"><ul class="navbar-nav ms-auto"><li class="nav-item"><a class="nav-link" href="index.html">Home</a></li><li class="nav-item"><a class="nav-link active" href="courses.html">Courses</a></li><li class="nav-item"><a class="nav-link" href="events.html">Events</a></li><li class="nav-item"><a class="nav-link" href="contact.html">Contact</a></li></ul></div></div></nav><main class="container mt-4"><h1>Courses</h1><div class="table-responsive"><table class="table table-striped"><thead><tr><th>Course</th><th>Duration</th><th>Seats</th></tr></thead><tbody><tr><td>B.E. CSE</td><td>4 years</td><td>240</td></tr><tr><td>B.E. ECE</td><td>4 years</td><td>120</td></tr><tr><td>MBA</td><td>2 years</td><td>60</td></tr></tbody></table></div></main><footer class="bg-dark text-white text-center py-3 mt-5"><small>&copy; 2026 CITE College | Bhavya Nirola, 2610991051</small></footer><script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

### `events.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Events | CITE College</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<nav class="navbar navbar-expand-md navbar-dark bg-dark"><div class="container"><a class="navbar-brand" href="index.html">CITE College</a><button class="navbar-toggler" data-bs-toggle="collapse" data-bs-target="#n"><span class="navbar-toggler-icon"></span></button><div id="n" class="collapse navbar-collapse"><ul class="navbar-nav ms-auto"><li class="nav-item"><a class="nav-link" href="index.html">Home</a></li><li class="nav-item"><a class="nav-link" href="courses.html">Courses</a></li><li class="nav-item"><a class="nav-link active" href="events.html">Events</a></li><li class="nav-item"><a class="nav-link" href="contact.html">Contact</a></li></ul></div></div></nav><main class="container mt-4"><h1>Events</h1><div class="row g-4"><div class="col-md-6"><img src="images/event.svg" class="img-fluid rounded" alt="Tech Fest banner" loading="lazy" width="600" height="300"></div><div class="col-md-6"><h3>Tech Fest 2026</h3><p>Hackathon, coding contests and workshops.</p><div class="alert alert-info">Registrations close soon.</div></div></div></main><footer class="bg-dark text-white text-center py-3 mt-5"><small>&copy; 2026 CITE College | Bhavya Nirola, 2610991051</small></footer><script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

Image files used: `images/event.svg` (see the folder).

## Description
A complete four-page responsive website (Home, Courses, Events, Contact). It uses semantic HTML5, custom CSS3 (gradient hero, hover transitions), and Bootstrap 5 (navbar, grid, cards, table, form, alert). Images use lazy loading, and the site is deployed on GitHub Pages.
