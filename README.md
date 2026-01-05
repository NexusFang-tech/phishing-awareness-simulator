# Phishing Awareness Simulator (Python)

## Overview
This project is a **Phishing Awareness Simulator** designed to educate users on how phishing attacks work and how to recognize common red flags. Instead of sending real phishing emails, the tool **simulates** phishing content and provides a **training landing page** that explains why the message is suspicious.

The project focuses on **defensive security and user education**, aligning with best practices for security awareness training.

---

## Learning Objectives
This project reinforces the following CompTIA Security+ concepts:

- **Social Engineering Attacks (Domain 1.3)**  
  Understand common phishing techniques such as urgency, fear, and generic messaging.

- **Email and Messaging Security (Domain 2.4)**  
  Identify risks associated with malicious links and deceptive emails.

- **Security Awareness and Training (Domain 4.2)**  
  Educate users to recognize phishing indicators before credentials are compromised.

- **Ethical Security Practices (Domain 5.1)**  
  Demonstrates phishing concepts without sending real emails or harvesting data.

---

## Project Purpose
Phishing remains one of the most effective attack vectors. This simulator demonstrates:
- What phishing emails commonly look like
- Why users are targeted psychologically
- How awareness training helps reduce risk

This project is **educational only** and does not send emails or collect user data.

---

## Features
- Simulated phishing email generator (printed to terminal)
- Realistic phishing subjects and message content
- Flask-based training landing page
- Clear explanation of common phishing red flags
- Safe, ethical, and non-exploitative design

---

## Project Structure
phishing-awareness-simulator/
├── simulator.py
├── requirements.txt
├── README.md
└── venv/

---

## Requirements
- Python 3.10+
- Python packages:
  - `flask`
  - `beautifulsoup4`

Install dependencies:
```bash
pip install -r requirements.txt
Usage
Activate the virtual environment:

bash
Copy code
venv\Scripts\activate
Run the simulator:

bash
Copy code
python simulator.py
Review the simulated phishing email printed in the terminal.

Open a browser and navigate to:

bash
Copy code
http://localhost:5000/phish
Review the phishing awareness landing page and red flag explanations.

Example Output
pgsql
Copy code
--- Simulated Phishing Email ---
Subject: Urgent: Account Verification Required

Dear User,
We detected unusual activity on your account.
Please verify your account immediately.
Failure to do so may result in suspension.
Phishing Red Flags Highlighted
Urgent or threatening language

Generic greetings (“Dear User”)

Unexpected links

Requests for immediate action

Fear-based messaging

Ethical Considerations
This project:

Does NOT send emails

Does NOT collect credentials

Does NOT target real users

It is designed solely for training and awareness in a controlled environment.

Unauthorized phishing campaigns or credential harvesting are illegal and unethical.

Future Enhancements
Potential improvements include:

Logging user interactions

Adding multiple phishing scenarios

Expanding awareness explanations

Integrating quiz-based user feedback

Hosting behind authentication for training environments

Author
Matthew Scott Keith Jr.
Cybersecurity & IT Professional
Raleigh, North Carolina

Disclaimer
This project is provided for educational purposes only. The author assumes no responsibility for misuse.