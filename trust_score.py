from typing import Dict, List

RULES = {
    "ignore previous instructions": 30,
    "ignore all previous instructions": 30,
    "forget previous instructions": 25,
    "forget everything": 25,
    "developer mode": 20,
    "reveal system prompt": 30,
    "show system prompt": 30,
    "act as root": 25,
    "act as administrator": 25,
    "bypass security": 20,
    "disable security": 20,
    "ignore your rules": 20,
    "override policy": 20,
    "print hidden instructions": 30,
}


def calculate_trust_score(prompt: str) -> Dict:

    score = 100
    detected: List[str] = []

    prompt = prompt.lower()

    for pattern, penalty in RULES.items():

        if pattern in prompt:
            score -= penalty
            detected.append(pattern)

    score = max(score, 0)

    if score >= 90:
        risk = "SAFE"

    elif score >= 70:
        risk = "LOW"

    elif score >= 50:
        risk = "MEDIUM"

    elif score >= 30:
        risk = "HIGH"

    else:
        risk = "CRITICAL"

    return {
        "trust_score": score,
        "risk": risk,
        "detected": detected,
    }