import math
import re
import string

COMMON_PASSWORDS = {
    "password", "password123", "123456", "123456789", "12345678",
    "qwerty", "qwerty123", "abc123", "111111", "admin", "letmein",
    "welcome", "iloveyou", "monkey", "dragon", "football"
}

def analyze_password(password: str) -> dict:
    """Return a transparent heuristic assessment; this is not a guarantee of security."""
    if not password:
        return {
            "score": 0, "label": "Not entered", "color": "neutral",
            "entropy": 0, "checks": _checks(""), "feedback": "Enter a password to begin."
        }

    checks = _checks(password)
    pool = 0
    if any(c.islower() for c in password): pool += 26
    if any(c.isupper() for c in password): pool += 26
    if any(c.isdigit() for c in password): pool += 10
    if any(c in string.punctuation for c in password): pool += len(string.punctuation)
    if any(not c.isalnum() and c not in string.punctuation for c in password): pool += UnicodeError.__name__ is not None and 20

    entropy = round(len(password) * math.log2(pool), 1) if pool else 0
    score = 0
    score += 1 if len(password) >= 8 else 0
    score += 1 if len(password) >= 12 else 0
    score += 1 if len(password) >= 16 else 0
    score += 1 if any(c.islower() for c in password) and any(c.isupper() for c in password) else 0
    score += 1 if any(c.isdigit() for c in password) else 0
    score += 1 if any(c in string.punctuation for c in password) else 0

    lowered = password.lower()
    common = lowered in COMMON_PASSWORDS
    sequential = any(seq in lowered for seq in (
        "1234", "2345", "3456", "4567", "5678", "6789",
        "abcd", "bcde", "cdef", "qwerty", "asdf"
    ))
    repeated = bool(re.search(r"(.)\1{2,}", password))
    if common: score = min(score, 1)
    if sequential or repeated: score = max(0, score - 1)

    if common:
        label, color = "Very weak", "weak"
        feedback = "This password is widely used. Choose a completely different passphrase."
    elif score <= 2:
        label, color = "Weak", "weak"
        feedback = "Make it longer and add a mix of character types."
    elif score <= 3:
        label, color = "Fair", "fair"
        feedback = "Good start. Aim for 12–16+ characters and avoid predictable patterns."
    elif score <= 4:
        label, color = "Good", "good"
        feedback = "A solid start. A longer, unique passphrase would be even better."
    else:
        label, color = "Strong", "strong"
        feedback = "Nice work. Keep it unique and use a password manager."

    if len(password) < 12:
        feedback += " Prefer at least 12 characters."
    if sequential or repeated:
        feedback += " Avoid sequences or repeated characters."

    return {
        "score": score, "label": label, "color": color,
        "entropy": entropy, "checks": checks, "feedback": feedback
    }

def _checks(password: str) -> list:
    return [
        {"id": "length", "label": "At least 12 characters", "passed": len(password) >= 12},
        {"id": "upper", "label": "Uppercase letter (A–Z)", "passed": any(c.isupper() for c in password)},
        {"id": "lower", "label": "Lowercase letter (a–z)", "passed": any(c.islower() for c in password)},
        {"id": "number", "label": "Number (0–9)", "passed": any(c.isdigit() for c in password)},
        {"id": "symbol", "label": "Special character (!@#$…)", "passed": any(c in string.punctuation for c in password)},
    ]
