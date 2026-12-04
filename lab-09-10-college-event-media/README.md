# Lab 09-10: College Event Page (Images, Audio, Video)

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Create a college event webpage incorporating images, audio, and video using appropriate HTML5 elements and attributes.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tech Fest 2026</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Tech Fest 2026</h1></header><main>
<figure><img src="assets/poster.svg" alt="Tech Fest 2026 poster" width="480"><figcaption>Official event poster</figcaption></figure>
<h2>Theme Song</h2>
<audio controls><source src="assets/theme.mp3" type="audio/mpeg">Your browser does not support audio.</audio>
<h2>Event Highlights</h2>
<video width="480" controls poster="assets/poster.svg"><source src="assets/highlights.mp4" type="video/mp4">Your browser does not support video.</video>
</main>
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

Image files used: `assets/poster.svg` (see the folder).

## Description
The `img` tag shows the poster with `alt`, `width` and `figcaption`. The `audio` and `video` tags use the `controls` attribute and `source` tags with fallback text. The video also has a `poster` image. Add your own `theme.mp3` and `highlights.mp4` to the `assets` folder.
