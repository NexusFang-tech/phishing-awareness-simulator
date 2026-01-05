#!/usr/bin/env python3
"""
Phishing Awareness Simulator
Author: Matthew Scott Keith Jr.
Purpose: Educate users on phishing red flags using simulated emails
"""

import random
from flask import Flask, render_template_string
from email.mime.text import MIMEText

def generate_phishing_email():
    subjects = [
        "Urgent: Account Verification Required",
        "Security Alert: Unusual Login Detected",
        "Action Required: Password Expiring Today",
        "Invoice Attached - Immediate Review Needed"
    ]

    bodies = [
        """
        <p>Dear User,</p>
        <p>We detected unusual activity on your account.</p>
        <p>Please <a href="{link}">verify your account</a> immediately.</p>
        <p>Failure to do so may result in suspension.</p>
        """,
        """
        <p>Your password will expire in 1 hour.</p>
        <p>Click <a href="{link}">here</a> to update your credentials.</p>
        """,
    ]

    subject = random.choice(subjects)
    body = random.choice(bodies).format(link="http://localhost:5000/phish")

    msg = MIMEText(body, "html")
    msg["Subject"] = subject

    print("\n--- Simulated Phishing Email ---")
    print(f"Subject: {subject}")
    print(body)

app = Flask(__name__)

@app.route("/phish")
def phishing_landing_page():
    return render_template_string("""
        <h1>Phishing Attempt Detected</h1>
        <p>This was a simulated phishing email.</p>
        <h3>Red Flags:</h3>
        <ul>
            <li>Urgent or threatening language</li>
            <li>Generic greeting</li>
            <li>Mismatched or unexpected link</li>
            <li>Request for credentials</li>
        </ul>
        <p>Always verify senders and links before clicking.</p>
    """)

def main():
    generate_phishing_email()
    print("\n[*] Starting phishing awareness web server. . .")
    app.run(debug=True)

if __name__ == "__main__":
    main()