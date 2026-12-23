from pydantic import ValidationError

from schemas import StudyPlan


sample = {
    "summary": "A short revision plan",
    "total_minutes": 60,
    "items": [
        {
            "task_id": "math-1",
            "reason": "It is due soon",
            "allocated_minutes": -5
        },
        {
            "task_id": "physics-1",
            "reason": "It fits the remaining time",
            "allocated_minutes": 20
        }
    ]
}

try:
    plan = StudyPlan.model_validate(sample)
    print("Valid plan:")
    print(plan.model_dump())
except ValidationError as error:
    print("Invalid plan:")
    print(error)