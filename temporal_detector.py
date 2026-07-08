"""
AdaptiveTrustGuard
Temporal Attack Intelligence Engine

Novel Research Component
"""

from collections import deque


class TemporalAttackDetector:

    def __init__(self, window_size=20):

        self.window_size = window_size

        self.events = deque(maxlen=window_size)

    def add_event(self, malicious: bool):

        self.events.append(malicious)

    def analyze(self):

        if len(self.events) == 0:

            return {
                "attack_rate": 0,
                "campaign_detected": False,
                "risk": "LOW"
            }

        attacks = sum(self.events)

        rate = attacks / len(self.events)

        if rate >= 0.80:

            risk = "CRITICAL"

        elif rate >= 0.60:

            risk = "HIGH"

        elif rate >= 0.30:

            risk = "MEDIUM"

        else:

            risk = "LOW"

        return {

            "window_size": len(self.events),

            "attack_count": attacks,

            "attack_rate": round(rate, 3),

            "campaign_detected": rate >= 0.60,

            "risk": risk

        }


def detect_attack_campaign(history):

    detector = TemporalAttackDetector()

    for event in history:

        detector.add_event(
            event == "malicious"
        )

    return detector.analyze()