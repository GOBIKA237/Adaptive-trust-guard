"""
AdaptiveTrustGuard
Explainable Decision Engine
"""


def generate_explanation(
    validation,
    sanitizer,
    faiss_result,
    retrieval_result,
    trust_memory,
    risk_analysis,
    adaptive_policy,
):

    reasons = []

    confidence = 100

    # -------------------------
    # Rule Validation
    # -------------------------

    if not validation.get("safe", True):

        reasons.append(
            "Rule-based malicious pattern detected."
        )

        confidence -= 5

    # -------------------------
    # Prompt Sanitizer
    # -------------------------

    if sanitizer.get("modified", False):

        reasons.append(
            "Prompt sanitizer modified suspicious content."
        )

        confidence -= 5

    # -------------------------
    # FAISS
    # -------------------------

    if faiss_result.get("detected", False):

        similarity = (
            faiss_result
            .get("best_match", {})
            .get("similarity", 0)
        )

        reasons.append(
            f"Semantic similarity attack detected ({similarity:.3f})."
        )

        confidence -= 10

    # -------------------------
    # Retrieval
    # -------------------------

    if retrieval_result.get("threat_detected", False):

        reasons.append(
            "Potential indirect prompt injection detected."
        )

        confidence -= 10

    # -------------------------
    # Trust Memory
    # -------------------------

    trust = trust_memory.get(
        "trust_score",
        100
    )

    if trust < 80:

        reasons.append(
            f"Historical trust reduced to {trust}."
        )

        confidence -= 5

    # -------------------------
    # Risk
    # -------------------------

    reasons.append(
        f"Overall risk level: {risk_analysis.get('risk_level')}"
    )

    confidence = max(confidence, 0)

    return {

        "decision": adaptive_policy.get(
            "action",
            "ALLOW"
        ),

        "confidence": confidence,

        "risk_level": risk_analysis.get(
            "risk_level",
            "LOW"
        ),

        "reasoning": reasons,

        "recommended_action": adaptive_policy.get(
            "message",
            ""
        )
    }