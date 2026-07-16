from pydantic import BaseModel


class AIResponse(BaseModel):
    answer: str
    tool_used: str
    success: bool


class FlowDecision(BaseModel):
    should_continue: bool
    reason: str


class EmployeeInfo(BaseModel):
    name: str
    department: str
    salary: int