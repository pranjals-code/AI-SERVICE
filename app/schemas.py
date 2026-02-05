from pydantic import BaseModel, Field


class TicketClassificationRequest(BaseModel):
    title: str = Field(..., min_length=1)
    description: str = Field(..., min_length=1)


class TicketClassificationResponse(BaseModel):
    priority: str
    category: str
    team: str
    confidence: float
