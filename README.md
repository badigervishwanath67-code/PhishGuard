🛡️ PhishGuard

Phishing URL Detection System

Project Description

PhishGuard is a Python-based web application that checks website URLs for suspicious patterns using rule-based detection.

Objectives

- To identify suspicious URL patterns.
- To extract URL characteristics.
- To classify URLs based on risk score.
- To provide a simple web interface for URL checking.

Technologies Used

- Python
- Streamlit
- Pandas
- Regular Expressions
- urllib.parse

Features

1. Accepts website URL as input.
2. Extracts URL length, domain and subdomain count.
3. Checks suspicious keywords and symbols.
4. Calculates a risk score.
5. Displays the result as:
   - Potentially Suspicious
   - No Obvious Warning
6. Displays a sample URL dataset.

How It Works

The system analyses the entered URL using predefined rules. It assigns risk points for suspicious patterns and displays the classification result.

Limitations

- Uses basic rule-based detection.
- May produce false positives.
- May miss newly created phishing URLs.
- Does not verify website ownership.
- HTTPS does not guarantee website safety.
- Uses a small illustrative sample dataset.

How to Run

1. Install Python.
2. Install required libraries: "pip install streamlit pandas"
3. Run: "streamlit run app.py"

Disclaimer

This is an educational project. The result does not guarantee that a website is safe or malicious.
