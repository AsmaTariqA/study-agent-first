from schemas import StudyPlan


def check_plan(
    plan: StudyPlan,
    tasks: list[dict],
    available_minutes: int
) -> list[str]:
    problems = []
    tasks_by_id = {task["id"]: task for task in tasks}
    seen = set()
    planned_minutes = 0

    for item in plan.items:
        planned_minutes += item.allocated_minutes

        if item.task_id in seen:
            problems.append(f"{item.task_id} appears twice.")
        seen.add(item.task_id)

        task = tasks_by_id.get(item.task_id)
        if task is None:
            problems.append(f"{item.task_id} is not a real task.")
        elif task["completed"]:
            problems.append(f"{item.task_id} is already completed.")

    if planned_minutes != plan.total_minutes:
        problems.append(
            f"Total says {plan.total_minutes}, "
            f"but the items add up to {planned_minutes}."
        )

    if planned_minutes > available_minutes:
        problems.append(
            f"Plan needs {planned_minutes} minutes, "
            f"but only {available_minutes} are available."
        )

    return problems