from memory.memory_bank import MemoryBank
from tools.mcp_store import MCPStoreTool
from agents.orchestrator import Orchestrator

def demo():
    mem = MemoryBank()
    mcp = MCPStoreTool(mem)
    orch = Orchestrator(memory_tool=mem, mcp_tool=mcp)

    user = "user_1"
    topic = "Algebra"

    print("=== Explanation + Quiz ===")
    pack = orch.explain_and_quiz_flow(user, topic)
    print(pack)

    print("=== Submit Quiz ===")
    answers = ["A","A","A"]
    result = orch.handle_quiz_submission(user, pack["quiz"], answers)
    print(result)

    print("=== Ask Doubt ===")
    print(orch.ask_doubt(user, "What is algebra?"))

    print("=== Study Plan ===")
    print(orch.create_study_plan(user, ["Algebra","Geometry","Trigonometry"], days=3))

if __name__ == "__main__":
    demo()
