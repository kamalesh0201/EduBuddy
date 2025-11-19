from datetime import datetime, timedelta

class PlannerAgent:
    def create_plan(self, topics: list, days: int = 7):
        plan = {}
        per_day = max(1, len(topics)//days + (1 if len(topics)%days else 0))
        start = datetime.now()
        idx = 0
        for d in range(days):
            date = (start + timedelta(days=d)).strftime("%Y-%m-%d")
            plan[date] = topics[idx: idx+per_day]
            idx += per_day
            if idx >= len(topics):
                break
        return {"days": days, "plan": plan}
