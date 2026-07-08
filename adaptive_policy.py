"""
AdaptiveTrustGuard
Progressive Zero Trust Policy Engine

Improved Version
Allows trust recovery while still blocking attacks.
"""


def evaluate_policy(
    trust_memory,
    risk_analysis,
    validation,
    faiss_result,
    retrieval_result,
):

    trust_score = trust_memory.get(
        "trust_score",
        100
    )

    risk_score = risk_analysis.get(
        "risk_score",
        0
    )

    malicious = (

        (not validation.get("safe", True))

        or faiss_result.get(
            "detected",
            False
        )

        or retrieval_result.get(
            "threat_detected",
            False
        )

    )

    # ---------------------------------
    # Critical Attack
    # ---------------------------------

    if malicious and risk_score >= 75:

        return {
            "level": 5,
            "action": "BLOCK",
            "message": (
                "Request blocked due to "
                "critical attack indicators."
            )
        }

    # ---------------------------------
    # High Risk
    # ---------------------------------

    if malicious and risk_score >= 50:

        return {
            "level": 4,
            "action": "CONTEXT_ISOLATION",
            "message": (
                "Request executed in "
                "isolated security mode."
            )
        }

    # ---------------------------------
    # Suspicious History
    # ---------------------------------

    if trust_score < 20:

        return {
            "level": 3,
            "action": "MONITOR",
            "message": (
                "Low trust user. "
                "Request allowed but monitored."
            )
        }

    # ---------------------------------
    # Medium Trust
    # ---------------------------------

    if trust_score < 50:

        return {
            "level": 2,
            "action": "MONITOR",
            "message": (
                "User trust reduced. "
                "Enhanced monitoring enabled."
            )
        }

    # ---------------------------------
    # Normal User
    # ---------------------------------

    return {
        "level": 1,
        "action": "ALLOW",
        "message": "Request allowed."
    }