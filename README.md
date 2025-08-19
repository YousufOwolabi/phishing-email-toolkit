# 🛡️ Phishing Email Toolkit

A simple phishing email analysis toolkit built in Python.  
It allows you to parse `.eml` files, extract metadata, find URLs, compute attachment hashes,  
and check URLs against **URLhaus threat intelligence feeds**.

---

## 📂 Project Structure

phishing-email-toolkit/
├── phishing_toolkit/
│ ├── init.py
│ ├── cli.py # Command-line interface
│ ├── core.py # Core logic (email parsing + URLhaus checks)
│ └── pycache/
├── samples/ # Example phishing emails (.eml)
│ └── sample.eml
├── reports/ # Generated reports (optional)
├── openphish.txt # OpenPhish feed (testing only)
├── online-valid.csv # PhishTank feed (testing only)
├── make_eml_from_openphish.py # Convert feed URLs into fake .eml samples
├── requirements.txt # Python dependencies
└── README.md

yaml
Copy
Edit

---

## 🚀 Installation

Clone the repository and install dependencies in a virtual environment:

```bash
git clone https://github.com/YousufOwolabi/phishing-email-toolkit.git
cd phishing-email-toolkit
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
⚡ Usage
Analyze a phishing email:

bash
Copy
Edit
python3 -m phishing_toolkit.cli samples/sample.eml
Example output:

perl
Copy
Edit
=== Email Metadata ===
From: attacker@evil.com
To: victim@target.com
Subject: Urgent password reset

=== Body Preview ===
Hello,

Your account has been compromised. Click the link below to reset your password:
http://malicious-login.evil/reset

=== Extracted URLs ===
- http://malicious-login.evil/reset

=== Attachments (SHA256) ===
No attachments found.

=== URLhaus Results ===
http://malicious-login.evil/reset → unknown
🔗 Threat Intel Integration
URLhaus (free API, no API key needed)

PhishTank / OpenPhish feeds included for generating test .eml samples

📑 Notes
This project is for educational and defensive security research only.

Do not use it on live email systems without permission.

Always run in a safe lab environment (like Kali Linux VM).

🛠️ Roadmap
 Export results to reports/ as .md or .html

 Add more threat intel feeds (optional)

 Improve attachment analysis
