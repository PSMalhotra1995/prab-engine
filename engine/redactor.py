import re

def redact_personal_info(text: str) -> str:
    # Replace potential names, phone numbers, emails
    text = re.sub(r"[A-Z][a-z]+ [A-Z][a-z]+", "[REDACTED NAME]", text)
    text = re.sub(r"[\w\.-]+@[\w\.-]+", "[REDACTED EMAIL]", text)
    text = re.sub(r"\b\d{10}\b", "[REDACTED PHONE]", text)
    return text
