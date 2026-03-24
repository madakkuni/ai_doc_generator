import re

def sanitize_text(text):
    """
    Enterprise-grade sanitizer to mask sensitive data safely
    """

    # ---------------- EMAIL ----------------
    text = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', 'masked@email.com', text)

    # ---------------- URL ----------------
    text = re.sub(r'https?://[^\s]+', 'https://masked-url', text)

    # ---------------- API KEYS / TOKENS ----------------
    text = re.sub(
        r'(?i)(api[_-]?key|token|secret|password)\s*[:=]\s*["\']?.+?["\']?',
        lambda m: f"{m.group(1)}=****",
        text
    )

    # ---------------- BEARER TOKEN ----------------
    text = re.sub(r'Bearer\s+[A-Za-z0-9\-\._~\+\/]+=*', 'Bearer ****', text)

    # ---------------- JSON KEY VALUES ----------------
    text = re.sub(
        r'"(apiKey|token|password|secret)"\s*:\s*".*?"',
        r'"\1": "****"',
        text,
        flags=re.IGNORECASE
    )

    # ---------------- CONNECTION STRINGS ----------------
    text = re.sub(
        r'(?i)(connectionstring|accountkey|sharedaccesskey)=([^;]+)',
        lambda m: f"{m.group(1)}=****",
        text
    )

    # ---------------- FILE PATHS (FIXED) ----------------
    text = re.sub(r'[A-Za-z]:\\[^\s]+', r'C:\\masked_path', text)

    # ---------------- IP ADDRESSES ----------------
    text = re.sub(r'\b\d{1,3}(\.\d{1,3}){3}\b', 'xxx.xxx.xxx.xxx', text)

    # ---------------- LONG HASH / KEYS ----------------
    text = re.sub(r'\b[A-Za-z0-9]{32,}\b', '****', text)

    return text