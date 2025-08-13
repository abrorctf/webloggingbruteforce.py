# webloggingbruteforce.py
A Python-based web login brute-forcer that tests multiple usernames and passwords against a target login form using the requests library. Detects valid credentials by checking for the absence of a specified error message in the server response.

# 🌐 Web Login Brute Forcer

A Python script for brute-forcing web login forms using the [Requests](https://docs.python-requests.org/en/latest/) library.  
It tries multiple usernames and passwords from a file, detecting valid credentials by checking for a known error message in the HTTP response.

---

## 📜 Description
This tool automates web login testing by:
- Iterating through a predefined list of usernames
- Reading potential passwords from a wordlist
- Sending POST requests to the target login form
- Comparing the server’s response against a specified error message

If the response does **not** contain the error message, it’s assumed the login was successful, and the tool reports the discovered username-password pair.

---

## 🚀 Features
- ✅ Supports multiple usernames
- ✅ Reads passwords from a wordlist
- ✅ Simple and lightweight
- ✅ Stops immediately when valid credentials are found

---

## 🛠 Requirements
- Python 3.x
- [Requests](https://docs.python-requests.org/en/latest/)

Install dependencies:
```bash
pip install requests

📂 Wordlist

The script uses:

    Usernames – stored in the usernames list inside the script

    Passwords – stored in the ../top_username.txt file by default

You can replace these with your own data.
💻 Usage

python3 webloggingbruteforce.py

Example:

input target: http://example.com/login
 Attempting user:password  ---  admin:123456
 Attempting user:password  ---  admin:admin123
Valid password admin123 was found to user admin

⚠ Disclaimer

This script is for educational and authorized penetration testing purposes only.
Do not use it against systems without explicit permission.
