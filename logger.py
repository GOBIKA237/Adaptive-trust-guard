import json
from pathlib import Path
from datetime import datetime

LOG_FILE = Path("logs/security_log.jsonl")

LOG_FILE.parent.mkdir(exist_ok=True)


def log_event(
    prompt,
    validation,
    sanitizer,
    trust,
    faiss_result,
    risk,
    retrieval,
    policy,
    trust_memory,
):
    event = {
        "timestamp": datetime.now().isoformat(),

        "prompt": prompt,

        "validation": validation,

        "sanitizer": sanitizer,

        "trust": trust,

        "faiss": faiss_result,

        "risk": risk,

        "retrieval": retrieval,

        "policy": policy,

        "trust_memory": trust_memory,
    }

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(event) + "\n")