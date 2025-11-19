from .tutor_agent import TutorAgent
from .doubt_agent import DoubtAgent
from .planner_agent import PlannerAgent
from .eval_agent import EvalAgent

class Orchestrator:
    def __init__(self, memory_tool, mcp_tool):
        self.memory = memory_tool
        self.mcp = mcp_tool
        self.tutor = TutorAgent()
        self.doubt = DoubtAgent()
        self.planner = PlannerAgent()
        self.eval = EvalAgent()

    def explain_and_quiz_flow(self, user_id: str, topic: str):
        explanation = self.tutor.generate_explanation(topic)
        quiz = self.eval.generate_quiz(topic)
        return {"explanation": explanation, "quiz": quiz}

    def handle_quiz_submission(self, user_id: str, quiz: dict, answers: list):
        result = self.eval.grade_quiz(quiz, answers)
        self.mcp.save_learning_log(user_id, {"type":"quiz", "topic": quiz["topic"], "result": result})
        self.memory.append_quiz_result(user_id, result)
        return result

    def ask_doubt(self, user_id: str, q: str):
        ans = self.doubt.answer_question(q)
        self.mcp.save_learning_log(user_id, {"type":"doubt", "question": q, "answer": ans})
        return ans

    def create_study_plan(self, user_id: str, topics: list, days: int = 7):
        plan = self.planner.create_plan(topics, days)
        self.mcp.save_learning_log(user_id, {"type":"plan", "plan": plan})
        return plan
