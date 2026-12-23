from pydantic import BaseModel, Field


class PlannedItem(BaseModel):
    task_id: str = Field(min_length=1)
    reason: str = Field(min_length=1, max_length=300)
    allocated_minutes: int = Field(gt=0, le=240)


class StudyPlan(BaseModel):
    summary: str = Field(min_length=1, max_length=500)
    total_minutes: int = Field(ge=0, le=1440)
    items: list[PlannedItem]