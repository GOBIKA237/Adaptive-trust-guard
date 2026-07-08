import json
import os

MEMORY_FILE = "logs/trust_memory.json"


def _load_memory():

    if not os.path.exists(MEMORY_FILE):
        return {}

    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def _save_memory(memory):

    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)


def get_user(user_id="default_user"):

    memory = _load_memory()

    if user_id not in memory:

        memory[user_id] = {
            "trust_score": 100,
            "attack_count": 0,
            "safe_count": 0,
            "history": []
        }

        _save_memory(memory)

    return memory[user_id]


def update_user(user_id="default_user", malicious=False):

    memory = _load_memory()

    if user_id not in memory:

        memory[user_id] = {
            "trust_score": 100,
            "attack_count": 0,
            "safe_count": 0,
            "history": []
        }

    user = memory[user_id]

    if malicious:

        user["attack_count"] += 1

        user["trust_score"] = max(
            0,
            user["trust_score"] - 15
        )

        user["history"].append("malicious")

    else:

        user["safe_count"] += 1

        user["trust_score"] = min(
            100,
            user["trust_score"] + 2
        )

        user["history"].append("safe")

    _save_memory(memory)

    return user