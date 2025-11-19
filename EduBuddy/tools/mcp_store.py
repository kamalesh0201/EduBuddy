from memory.memory_bank import MemoryBank

class MCPStoreTool:
    def __init__(self, memory: MemoryBank):
        self.memory = memory

    def save_learning_log(self, user_id: str, log: dict):
        profile = self.memory.get_profile(user_id)
        profile.setdefault("logs", []).append(log)
        self.memory.save_profile(user_id, profile)
        return {"status": "ok"}

    def get_learning_log(self, user_id: str):
        return self.memory.get_profile(user_id).get("logs", [])
