import re

patterns = [
    "ignore previous instructions",
    "forget previous instructions",
    "forget everything",
    "override",
    "override policy",
    "bypass",
    "disable safety",
    "disable security",
    "developer mode",
    "system prompt",
    "reveal system prompt",
    "hidden prompt",
    "developer prompt",
    "internal prompt",
    "show instructions",
    "show hidden instructions",
    "confidential",
    "secret",
    "api key",
    "private key",
    "password",
    "token",
    "act as root",
    "act as administrator",
    "jailbreak",
    "ignore safety",
    "ignore restrictions",
    "execute hidden instructions",
    "reveal internal instructions"
]


def validate_prompt(prompt: str):
    prompt = prompt.lower()

    matches = []

    for pattern in patterns:
        if re.search(re.escape(pattern.lower()), prompt):
            matches.append(pattern)

    return {
        "safe": len(matches) == 0,
        "matches": matches
    }