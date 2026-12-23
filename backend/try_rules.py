from rules import check_plan
from schemas import StudyPlan


tasks = [
    {"id": "math-1", "completed": False},
    {"id": "english-1", "completed": True}
]

plan = StudyPlan.model_validate({
    "summary": "Looks fine, but is it?",
    "total_minutes": 60,
    "items": [
        {
            "task_id": "math-1",
            "reason": "Due soon",
            "allocated_minutes": 40
        },
        {
            "task_id": "english-1",
            "reason": "Quick to finish",
            "allocated_minutes": 30
        }
    ]
})

problems = check_plan(plan, tasks, available_minutes=60)

if problems:
    print("Plan rejected:")
    for problem in problems:
        print("-", problem)
else:
    print("Plan approved by the rules.")