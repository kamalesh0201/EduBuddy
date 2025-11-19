import random

class EvalAgent:
    def generate_quiz(self, topic: str, num_q: int = 3):
        quiz = []
        for i in range(num_q):
            quiz.append({
                "q": f"What is concept {i+1} of {topic}?",
                "options": ["A","B","C","D"],
                "answer": random.choice(["A","B","C","D"])
            })
        return {"topic": topic, "quiz": quiz}

    def grade_quiz(self, quiz: dict, answers: list):
        correct = 0
        weak_topics = []
        for q,a in zip(quiz["quiz"], answers):
            if a == q["answer"]:
                correct += 1
            else:
                weak_topics.append(quiz["topic"])
        score = int((correct / len(quiz["quiz"])) * 100)
        return {"score": score, "weak_topics": weak_topics}
