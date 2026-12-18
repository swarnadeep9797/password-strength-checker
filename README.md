# PassGuard: Password Strength Checker

A clean, private, real-time password strength checker built with Flask, HTML, CSS, and JavaScript. It works on desktop and mobile.

## Live Demo

[https://YOUR-RENDER-LINK.onrender.com](https://password-strength-checker-sxe6.onrender.com)

The site is hosted on a free plan, so the first visit after a quiet period may take about 50 seconds to load.

## Features

- Real-time password strength feedback
- Checks length, uppercase, lowercase, numbers, and symbols
- Responsive design for phones, tablets, and desktops
- Passwords are checked for strength only

## Tech Stack

- Python, Flask
- HTML, CSS, JavaScript
- Gunicorn
- Deployed on Render

## Run Locally

```bash
git clone https://github.com/swarnadeep9797/password-strength-checker.git
cd password-strength-checker
python -m pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## Project Structure

```
app.py            Flask app and routes
strength.py       Password strength logic
templates/        HTML pages
static/           CSS and assets
requirements.txt  Dependencies
```

## Author

Swarnadeep
