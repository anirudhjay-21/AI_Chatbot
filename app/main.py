from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List
from app.models.state import DisputeState, retrievedEvidence
from app.agents.intent_agent import intent_agent

app = FastAPI(title="Transaction Dispute Assistant")


class ChatRequest(BaseModel):
    user_query: str = Field(..., min_length=1)
    evidence: List[retrievedEvidence] = Field(default_factory=list)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/intent")
def classify_intent(request: ChatRequest):
    state = DisputeState(user_query=request.user_query.strip())
    updated_state = intent_agent(state)
    return updated_state