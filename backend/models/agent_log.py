from pydantic import BaseModel


class AgentLog(BaseModel):
    agent_name: str

    timestamp: str

    decision: str

    reasoning_summary: str

    confidence_score: float

    status: str