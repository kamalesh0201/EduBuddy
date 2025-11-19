from utils.gemini_config import get_model

class TutorAgent:
    def __init__(self):
        self.model = get_model()

    def generate_explanation(self, topic: str, level: str="basic"):
        prompt = f"""
Explain the topic '{topic}' in a {level} level format.
Include:
- Simple explanation
- Two examples
- One practice question
Make it easy to understand.
"""
        response = self.model.generate_content(prompt)
        return {
            "topic": topic,
            "level": level,
            "explanation": response.text
        }
