# Lab 01-02: Client-Server Architecture and HTTP in Browser DevTools

**Name:** Bhavya Nirola | **Roll No:** 2610991051 | **Course:** Introduction to Web Technologies (26CSE0106)

## Question
Explain Client–Server Architecture and observe HTTP Requests and Responses using Browser Developer Tools.

## Code
### `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>HTTP Demo</title>

<link rel="stylesheet" href="style.css">
</head>
<body>
<header><h1>Client-Server / HTTP Demo</h1></header>
<main><p>This page (the client) asks the server for <code>data.json</code>. Open DevTools (F12) > Network tab and reload.</p>
<button id="btn">Fetch data.json (GET)</button><pre id="out"></pre></main>
<script>
document.getElementById('btn').addEventListener('click', async () => {
  const r = await fetch('data.json');
  document.getElementById('out').textContent = 'Status: ' + r.status + ' ' + r.statusText + '\n' + JSON.stringify(await r.json(), null, 2);
});
</script>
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

### `data.json`
```json
{
  "course": "Introduction to Web Technologies",
  "message": "Hello from the server"
}
```

## Description
A client (the browser) sends an HTTP request to a server, and the server sends back a response with a status code, headers and the content. This page has a button that requests `data.json` using the GET method. In the browser's Developer Tools (F12 > Network tab) we can see the request URL, method, status code (200 OK) and the request and response headers. Run it with `python -m http.server 8000` so the request goes to a real server.
