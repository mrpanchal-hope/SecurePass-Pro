from flask import Flask, render_template, request
import math
import re
import random
import string

app = Flask(__name__)

COMMON_PASSWORDS = [
    "123456",
    "password",
    "qwerty",
    "admin",
    "abc123",
    "welcome",
    "letmein",
    "root",
    "test123"
]


# ==========================
# ENTROPY CALCULATOR
# ==========================

def calculate_entropy(password):

    charset = 0

    if re.search(r'[a-z]', password):
        charset += 26

    if re.search(r'[A-Z]', password):
        charset += 26

    if re.search(r'[0-9]', password):
        charset += 10

    if re.search(r'[^a-zA-Z0-9]', password):
        charset += 32

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)

    return round(entropy, 2)


# ==========================
# PASSWORD ANALYZER
# ==========================

def analyze_password(password):

    score = 0
    suggestions = []

    # Length

    if len(password) >= 12:
        score += 25
    elif len(password) >= 8:
        score += 15
    else:
        suggestions.append("Increase password length to at least 12 characters")

    # Lowercase

    if re.search(r'[a-z]', password):
        score += 20
    else:
        suggestions.append("Add lowercase letters")

    # Uppercase

    if re.search(r'[A-Z]', password):
        score += 20
    else:
        suggestions.append("Add uppercase letters")

    # Numbers

    if re.search(r'[0-9]', password):
        score += 20
    else:
        suggestions.append("Add numeric digits")

    # Special Characters

    if re.search(r'[^a-zA-Z0-9]', password):
        score += 15
    else:
        suggestions.append("Add special characters")

    # Entropy

    entropy = calculate_entropy(password)

    # Common Password Check

    if password.lower() in COMMON_PASSWORDS:

        strength = "Very Weak"

        suggestions.append(
            "Password found in common password database"
        )

        score = min(score, 25)

    elif score <= 40:
        strength = "Weak"

    elif score <= 60:
        strength = "Medium"

    elif score <= 80:
        strength = "Strong"

    else:
        strength = "Very Strong"

    # Crack Time Estimation

    if entropy < 30:
        crack_time = "Few Seconds"

    elif entropy < 50:
        crack_time = "Few Minutes"

    elif entropy < 70:
        crack_time = "Several Days"

    elif entropy < 90:
        crack_time = "Several Months"

    else:
        crack_time = "Several Years"

    # Threat Level

    if score <= 30:
        threat_level = "CRITICAL"

    elif score <= 50:
        threat_level = "HIGH"

    elif score <= 75:
        threat_level = "MEDIUM"

    else:
        threat_level = "LOW"

    # Attack Simulation

    dictionary_risk = max(5, 100 - score)

    hybrid_risk = max(5, 90 - score)

    bruteforce_risk = max(5, 80 - score)

    return {
        "score": score,
        "strength": strength,
        "entropy": entropy,
        "crack_time": crack_time,
        "suggestions": suggestions,
        "threat_level": threat_level,
        "dictionary_risk": dictionary_risk,
        "hybrid_risk": hybrid_risk,
        "bruteforce_risk": bruteforce_risk
    }


# ==========================
# PASSWORD GENERATOR
# ==========================

def generate_password():

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*()_+-="
    )

    password = ''.join(
        random.choice(characters)
        for _ in range(16)
    )

    return password


# ==========================
# HOME PAGE
# ==========================

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        if "generate" in request.form:

            generated_password = generate_password()

            analysis = analyze_password(
                generated_password
            )

            result = {
                "password": generated_password,
                **analysis
            }

        else:

            password = request.form["password"]

            analysis = analyze_password(
                password
            )

            result = {
                "password": password,
                **analysis
            }

    return render_template(
        "index.html",
        result=result
    )


# ==========================
# RUN APPLICATION
# ==========================

if __name__ == "__main__":

    app.run(
        debug=True
    )