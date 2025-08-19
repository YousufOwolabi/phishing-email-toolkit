import email
from bs4 import BeautifulSoup
import hashlib
import requests
import re

# --- Parse .eml file ---
def parse_eml(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        msg = email.message_from_file(f)

    # Convert headers into dictionary
    headers = dict(msg.items())

    body = ""
    attachments = []

    # Extract body & attachments
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            if content_type == "text/plain":
                try:
                    body += part.get_payload(decode=True).decode(errors="ignore")
                except:
                    pass
            elif content_type == "text/html":
                try:
                    html = part.get_payload(decode=True).decode(errors="ignore")
                    body += BeautifulSoup(html, "html.parser").get_text()
                except:
                    pass
            if part.get_filename():
                try:
                    content = part.get_payload(decode=True)
                    sha256 = hashlib.sha256(content).hexdigest()
                    attachments.append(sha256)
                except:
                    pass
    else:
        try:
            body = msg.get_payload(decode=True).decode(errors="ignore")
        except:
            body = msg.get_payload()

    # Extract URLs from body
    urls = re.findall(r'http[s]?://\S+', body)

    return headers, body, urls, attachments


# --- Check URLhaus (no API key needed) ---
def check_urlhaus(url):
    api = "https://urlhaus-api.abuse.ch/v1/url/"
    try:
        r = requests.post(api, data={"url": url}, timeout=10)
        if r.status_code == 200:
            return r.json()
        else:
            return {"error": f"HTTP {r.status_code}"}
    except Exception as e:
        return {"error": str(e)}


# --- Full analysis function ---
def analyze_eml(path):
    headers, body, urls, attachments = parse_eml(path)

    results = {
        "headers": headers,
        "body": body,
        "urls": urls,
        "attachments": attachments,
        "urlhaus": {}
    }

    for url in urls:
        results["urlhaus"][url] = check_urlhaus(url)

    return results

