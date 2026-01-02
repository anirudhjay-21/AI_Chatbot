from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from enum import Enum

class DisputeIntent(str, Enum):
    REFUND = "refund"
    DUPLICATE = "duplicate"
    FAILED = "failed"
    CHARGEBACK = "chargeback"
    UNKNOWN = "unknown"

class Transaction(BaseModel):
    transaction_id: str
    amount: float
    currency: str
    date: str  
    merchant: str
    status: str
    description: Optional[str] = None

class retrievedEvidence(BaseModel):
    source : str
    evidence : str

class DisputeDecision(BaseModel):
    outcome: str
    reason: str
    escalation_required : bool = False


class DisputeState(BaseModel):

    user_query : str
    intent : DisputeIntent = DisputeIntent.UNKNOWN
    intent_confidence : Optional[float] = None

    transaction : Optional[Transaction] = None

    #Evidence retrieved from Database
    evidence : List[retrievedEvidence] = Field(default_factory = list)

    decision : Optional[DisputeDecision] = None 

    response : Optional[str] = None
    errors : List[str] = Field(default_factory = list)


