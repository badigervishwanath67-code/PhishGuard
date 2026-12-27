import streamlit as st
from urllib.parse import urlparse
import re

st.set_page_config(page_title="PhishGuard", page_icon="🛡️", layout="centered")

st.markdown("""
<style>
.stApp {background-color: #101827; color: white;}
h1 {color: #38bdf8; text-align: center;}
.stButton>button {
    background: #0284c7; color: white;
    width: 100%; border-radius: 10px;
    height: 3em; font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ PhishGuard")
st.subheader("Phishing URL Detection System")
st.write("Check a website URL for suspicious patterns.")

url = st.text_input("Enter Website URL", placeholder="https://example.com")

def scan_url(url):
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url

    parsed = urlparse(url)
    domain = parsed.hostname or ""
    score = 0
    reasons = []

    if len(url) > 75:
        score += 1
        reasons.append("Unusually long URL")

    if re.search(r"@", url):
        score += 1
        reasons.append("Contains @ symbol")

    if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain):
        score += 1
        reasons.append("Uses an IP address")

    words = ["login", "verify", "secure", "update",
             "bank", "password", "account"]

    found = [w for w in words if w in url.lower()]
    if found:
        score += 1
        reasons.append("Suspicious words found: " + ", ".join(found))

    if parsed.scheme == "http":
        score += 1
        reasons.append("Does not use HTTPS")

    return score, reasons

if st.button("🔍 SCAN URL"):
    if not url.strip():
        st.warning("Please enter a URL.")
    else:
        score, reasons = scan_url(url.strip())

        if score >= 2:
            st.error("⚠️ Potentially Suspicious")
        else:
            st.success("✅ No Obvious Warning")

        st.write("Risk score:", score)
        if reasons:
            st.write("Warning signs:")
            for reason in reasons:
                st.write("•", reason)
        else:
            st.write("No suspicious patterns detected.")

st.caption("Educational tool only. This scan cannot guarantee that a website is safe.")
