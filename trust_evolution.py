"""
AdaptiveTrustGuard

Dynamic Trust Evolution Engine

Research Contribution
"""


def clamp(value, minimum=0, maximum=100):
    return max(minimum, min(maximum, value))


def compute_trust(
    previous_trust,
    validation,
    sanitizer,
    faiss_result,
    retrieval_result,
):
    """
    Adaptive Trust Evolution

    T_new =
        0.50 * previous_trust
      + 0.20 * behaviour
      + 0.15 * semantic
      + 0.15 * retrieval

    Returns:
        updated trust score
    """

    # -------------------------
    # Behaviour Component
    # -------------------------

    behaviour = 100

    if not validation.get("safe", True):
        behaviour -= 60

    if sanitizer.get("modified", False):
        behaviour -= 20

    behaviour = clamp(behaviour)

    # -------------------------
    # Semantic Component
    # -------------------------

    semantic = 100

    if faiss_result.get("detected", False):

        similarity = (
            faiss_result
            .get("best_match", {})
            .get("similarity", 0)
        )

        semantic = int(
            (1 - similarity) * 100
        )

    semantic = clamp(semantic)

    # -------------------------
    # Retrieval Component
    # -------------------------

    retrieval = 100

    if retrieval_result.get(
        "threat_detected",
        False
    ):
        retrieval = 20

    retrieval = clamp(retrieval)

    # -------------------------
    # Final Dynamic Trust
    # -------------------------

    trust = (

        0.50 * previous_trust +

        0.20 * behaviour +

        0.15 * semantic +

        0.15 * retrieval

    )

    trust = int(clamp(trust))

    return {

        "previous_trust": previous_trust,

        "behaviour_score": behaviour,

        "semantic_score": semantic,

        "retrieval_score": retrieval,

        "dynamic_trust": trust
    }