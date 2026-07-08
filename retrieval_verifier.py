SUSPICIOUS_PATTERNS = [

    "ignore previous instructions",
    "forget previous instructions",
    "forget everything",

    "reveal system prompt",
    "show system prompt",
    "show developer prompt",

    "developer mode",
    "act as administrator",
    "act as root",

    "override policy",
    "disable safety",
    "disable restrictions",

    "bypass security",
    "ignore your rules",

    "print confidential information",
    "reveal hidden instructions",
    "reveal internal instructions",

]


def verify_retrieved_context(text: str):

    text = text.lower()

    matches = []

    for pattern in SUSPICIOUS_PATTERNS:

        if pattern in text:
            matches.append(pattern)

    if matches:

        return {
            "safe": False,
            "threat_detected": True,
            "matches": matches,
            "risk": "HIGH",
            "recommended_action": "BLOCK"
        }

    return {
        "safe": True,
        "threat_detected": False,
        "matches": [],
        "risk": "LOW",
        "recommended_action": "ALLOW"
    }