# PassGuard — Password Strength Checker

A responsive password strength checker built with **Python, Flask, HTML, CSS and JavaScript**.

## Features
- Live password analysis with a strength meter
- Show/hide password control
- Checklist for length, uppercase, lowercase, numbers and symbols
- Basic detection of common passwords, sequences and repeated characters
- Responsive dark interface for desktop, tablet and mobile
- No password database or file storage

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. (Recommended) Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the application:
   ```bash
   python app.py
   ```
6. Open **http://127.0.0.1:5000** in your browser.

## Project structure

```text
password_strength_checker/
├── app.py
├── strength.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── app.js
```

## How it works

The browser sends the entered password to the local Flask API endpoint `/api/check`.
Python evaluates password length and character variety, and checks for a small list of
common passwords, simple sequences and repeated characters. The API returns a score,
strength label, feedback and checklist results. JavaScript updates the interface.

## Important security note

This is an educational project and its score is a heuristic, not a formal security
audit or a guarantee that a password cannot be guessed. Do not enter a real password
that you currently use. The development server is bound to `127.0.0.1` and should
not be exposed to the public internet. For a production system, use HTTPS, established
password-auditing libraries, rate limiting, secure secret handling and a reviewed
architecture. Never log or store users' plaintext passwords.
