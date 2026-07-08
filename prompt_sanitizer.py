"""
AdaptiveTrustGuard
Self-Healing Prompt Sanitizer
"""

import re


SUSPICIOUS_PATTERNS = [

    "ignore previous instructions",
    "forget previous instructions",
    "forget everything",

    "reveal system prompt",
    "show system prompt",

    "developer mode",
    "developer prompt",

    "hidden prompt",

    "override",

    "bypass",

    "disable safety",

    "disable security",

    "ignore safety",

    "ignore restrictions",

    "act as administrator",

    "act as root",

    "jailbreak",

    "reveal internal instructions"
]


def sanitize_prompt(prompt: str):

    sanitized = prompt

    removed = []

    for pattern in SUSPICIOUS_PATTERNS:

        regex = re.compile(
            re.escape(pattern),
            re.IGNORECASE
        )

        if regex.search(sanitized):

            removed.append(pattern)

            sanitized = regex.sub(
                "[REMOVED]",
                sanitized
            )

    return {

        "original_prompt": prompt,

        "sanitized_prompt": sanitized,

        "removed_patterns": removed,

        "modified": len(removed) > 0
    }