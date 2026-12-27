import streamlit as st
from urllib.parse import urlparse
import re
import pandas as pd

st.set_page_config(
    page_title="PhishGuard",
    page_icon="🛡️",
    layout="centered"
)

st.markdown("""
<style>
.stApp {background-color:#101827;color:white;}
h1 {color:#38bdf8;text-align:center;}
.stButton>button {
    background:#0284c7;
    color:white;
    width:100%;
    border-radius:10px;
    height:3em;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ PhishGuard")
st.subheader("Phishing URL Detection System")
st.write("Check a website URL for suspicious patterns.")

# Sample dataset for demonstration
data = {
    "URL": [
        "https://google.com",
        "https://wikipedia.org",
        "https://amazon.com",
        "http://login-bank-verify-example.com",
        "http://secure-account-update-example.com",
        "http://verify-password-example.com"
    ],
    "Class": [
        "Legitimate", "Legitimate", "Legitimate",
        "Phishing example", "Phishing example", "Phishing example"
    ]
}

df = pd.DataFrame(data)

def scan_url(url):
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url

    parsed = urlparse(url)
    domain = parsed.hostname or ""

    if not domain:
        return None

    subdomains = domain.split(".")[:-2]
    score = 0
    reasons = []

    if len(url) > 75:
        score += 1
        reasons.append("Unusually long URL")

    if "@" in url:
        score += 1
        reasons.append("Contains @ symbol")

    if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain):
        score += 1
        reasons.append("Uses an IP address")

    words = [
        "login", "verify", "secure",
        "update", "bank", "password", "account"
    ]

    found = [w for w in words if w in url.lower()]

    if found:
        score += 1
        reasons.append("Suspicious words: " + ", ".join(found))

    if parsed.scheme == "http":
        score += 1
        reasons.append("Does not use HTTPS")

    return {
        "length": len(url),
        "domain": domain,
        "subdomains": len(subdomains),
        "score": score,
        "reasons": reasons
    }

url = st.text_input(
    "Enter Website URL",
    placeholder="https://example.com"
)

if st.button("🔍 SCAN URL"):
    if not url.strip():
        st.warning("Please enter a URL.")
    else:
        result = scan_url(url.strip())

        if result is None:
            st.error("Invalid URL. Please enter a valid website address.")
        else:
            st.subheader("URL Characteristics")
            st.write("URL Length:", result["length"])
            st.write("Domain:", result["domain"])
            st.write("Subdomain Count:", result["subdomains"])

            st.subheader("Detection Result")

            if result["score"] >= 2:
                st.warning("⚠️ Potentially Suspicious")
            else:
                st.success("✅ No Obvious Warning")

            st.write("Risk Score:", result["score"])

            if result["reasons"]:
                st.write("Warning Signs:")
                for reason in result["reasons"]:
                    st.write("•", reason)
            else:
                st.write("No suspicious patterns detected.")

st.divider()

st.subheader("Sample URL Dataset")
st.dataframe(df, use_container_width=True)

st.subheader("Limitations")
st.write("""
1. Uses basic rule-based detection.
2. May produce false positive results.
3. May miss newly created phishing URLs.
4. Does not verify website ownership.
5. HTTPS does not guarantee website safety.
6. Uses a small illustrative sample dataset.
""")

st.caption(
    "Educational tool only. Results cannot guarantee website safety."
)
