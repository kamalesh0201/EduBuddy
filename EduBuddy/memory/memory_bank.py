import json
from typing import Dict, Any

class MemoryBank:
    def __init__(self, path="memory_store.json"):
        self.path = path
        try:
            with open(self.path, "r") as f:
                self.store = json.load(f)
        except:
            self.store = {}

    def get_profile(self, user_id: str) -> Dict[str, Any]:
        return self.store.get(user_id, {"quizzes": [], "weak_topics": {}, "preferences": {}})

    def save_profile(self, user_id: str, profile: Dict[str, Any]):
        self.store[user_id] = profile
        self._flush()

    def append_quiz_result(self, user_id: str, result: Dict[str, Any]):
        profile = self.get_profile(user_id)
        profile["quizzes"].append(result)
        for t in result.get("weak_topics", []):
            profile["weak_topics"][t] = profile["weak_topics"].get(t, 0) + 1
        self.save_profile(user_id, profile)

    def _flush(self):
        with open(self.path, "w") as f:
            json.dump(self.store, f, indent=2)
