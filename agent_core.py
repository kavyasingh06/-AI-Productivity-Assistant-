from task_planner import plan_task
from research_assistant import research_tool

def run_agent(task: str, research_text: str):
    plan = plan_task(task)
    summary = research_tool(research_text)
    return plan, summary
