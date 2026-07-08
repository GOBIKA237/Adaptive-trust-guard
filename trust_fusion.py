"""
AdaptiveTrustGuard
Multi-Dimensional Trust Fusion Engine

Novel Research Component
"""


def clamp(x):
    return max(0, min(100, int(x)))


def fuse_trust(
    trust_evolution,
    trust_memory,
    risk_analysis,
    faiss_result,
    retrieval_result,
):

    dynamic_trust = trust_evolution.get(
        "dynamic_trust",
        100
    )

    memory_trust = trust_memory.get(
        "trust_score",
        100
    )

    risk_score = risk_analysis.get(
        "risk_score",
        0
    )

    semantic_score = 100

    if faiss_result.get("detected", False):

        similarity = (
            faiss_result
            .get("best_match", {})
            .get("similarity", 0)
        )

        semantic_score = int(
            (1 - similarity) * 100
        )

    retrieval_score = 100

    if retrieval_result.get(
        "threat_detected",
        False
    ):
        retrieval_score = 20

    fused = (

        0.40 * dynamic_trust +

        0.30 * memory_trust +

        0.15 * semantic_score +

        0.15 * retrieval_score

    )

    fused = clamp(fused)

    if risk_score >= 90:
        level = "CRITICAL"

    elif risk_score >= 70:
        level = "HIGH"

    elif risk_score >= 40:
        level = "MEDIUM"

    else:
        level = "LOW"

    return {

        "dynamic_trust": dynamic_trust,

        "memory_trust": memory_trust,

        "semantic_score": semantic_score,

        "retrieval_score": retrieval_score,

        "fused_trust": fused,

        "risk_level": level
    }