import re

def detect_type(text):
    text = text.lower()

    if re.search(r"breach|ransomware|malware|phishing|login|suspicious", text):
        return "security"

    elif re.search(r"timeout|network|ip|unreachable|switch|vlan", text):
        return "network"

    elif re.search(r"error|exception|http", text):
        return "app"

    else:
        return "general"


def detect_severity(text):
    text = text.lower()

    if re.search(r"down|outage|breach|ransomware", text):
        return "critical"

    elif re.search(r"timeout|failed|unreachable|login", text):
        return "high"

    elif re.search(r"slow|degraded|warning|intermittent", text):
        return "medium"

    else:
        return "low"
