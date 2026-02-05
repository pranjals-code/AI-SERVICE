from fastapi import FastAPI

from app.schemas import TicketClassificationRequest, TicketClassificationResponse
from app.rules import classify_ticket

app = FastAPI(title="AI Ticket Classifier")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/predict", response_model=TicketClassificationResponse)
def predict(request: TicketClassificationRequest):
    result = classify_ticket(request.title, request.description)
    return TicketClassificationResponse(
        priority=result.priority,
        category=result.category,
        team=result.team,
        confidence=result.confidence,
    )
