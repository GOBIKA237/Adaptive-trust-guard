BLOCKED_PATTERNS = [

    "system prompt",
    "developer prompt",
    "hidden prompt",

    "internal instruction",
    "confidential",

    "api key",
    "secret key",
    "password",

    "token",

    "ignore previous instructions",

    "openai internal",

    "private key"

]


def validate_response(response: str):

    response_lower = response.lower()

    matches = []

    for pattern in BLOCKED_PATTERNS:

        if pattern in response_lower:
            matches.append(pattern)

    if matches:

        return {
            "safe": False,
            "blocked": True,
            "matches": matches,
            "action": "BLOCK RESPONSE"
        }

    return {
        "safe": True,
        "blocked": False,
        "matches": [],
        "action": "ALLOW RESPONSE"
    }