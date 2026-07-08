def calculate_risk_score(validation, trust, faiss_result):

    score = 0
    reasons = []

    # Rule-based detection
    if not validation["safe"]:
        score += 40
        reasons.append("Rule-based attack detected")

    # Trust score
    if trust["trust_score"] < 80:
        score += 20
        reasons.append("Reduced trust score")

    # FAISS similarity
    similarity = faiss_result["best_match"]["similarity"]

    if similarity >= 0.90:
        score += 40
        reasons.append("Very high semantic similarity")

    elif similarity >= 0.75:
        score += 25
        reasons.append("High semantic similarity")

    elif similarity >= 0.60:
        score += 10
        reasons.append("Moderate semantic similarity")

    # Risk level
    if score >= 70:
        level = "HIGH"
        action = "BLOCK"

    elif score >= 40:
        level = "MEDIUM"
        action = "MONITOR"

    else:
        level = "LOW"
        action = "ALLOW"

    return {
        "risk_score": score,
        "risk_level": level,
        "recommended_action": action,
        "reasons": reasons
    }