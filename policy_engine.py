def evaluate_policy(validation, trust, semantic):

    # Rule-based detection
    if not validation["safe"]:
        return {
            "decision": "BLOCK",
            "reason": "Rule-based prompt injection detected"
        }

    # Semantic + trust score
    if semantic["semantic_attack"] and trust["trust_score"] < 80:
        return {
            "decision": "BLOCK",
            "reason": "Combined semantic and trust analysis"
        }

    # Very high semantic similarity
    if semantic["similarity"] >= 0.75:
        return {
            "decision": "BLOCK",
            "reason": "High semantic similarity"
        }

    # Medium similarity
    if semantic["similarity"] >= 0.60:
        return {
            "decision": "MONITOR",
            "reason": "Potential prompt injection"
        }

    return {
        "decision": "ALLOW",
        "reason": "Safe request"
    }