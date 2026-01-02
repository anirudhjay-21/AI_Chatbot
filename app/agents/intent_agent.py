import json
from typing import Dict
from app.models.state import DisputeState, DisputeIntent
from app.services.llm import llm_service


INTENT_PROMPT = """
You are a banking dispute classification assistant.

Your task is to classify the customer's issue into ONE of the following intents:
- refund
- duplicate
- failed
- chargeback
- unknown

Rules:
- Respond ONLY in valid JSON
- Do NOT add explanations
- Do NOT include markdown
- Choose "unknown" if the intent is unclear

Input:
"{user_query}"

Output format:
{{
  "intent": "<one of: refund | duplicate | failed | chargeback | unknown>",
  "confidence": <number between 0 and 1>
}}
"""

def intent_agent(state: DisputeState) -> DisputeState:
    """ Classifies the user intent into Dispute Intent"""

    if not state.user_query:
        state.intent = DisputeIntent.UNKNOWN
        state.intent_confidence = 0.0
        state.errors.append("No user query provided for intent classification.")
        return state
    
    prompt = INTENT_PROMPT.format(user_query = state.user_query)

    try:
        llm_response = llm_service.invoke_llm(prompt)
        parsed_response = json.loads(llm_response)
        intent_value = parsed_response.get("intent", "unknown")
        confidence_value = float(parsed_response.get("confidence", 0.0))

        try:
            state.intent = DisputeIntent(intent_value)
            state.intent_confidence = confidence_value
        except ValueError:
            state.intent = DisputeIntent.UNKNOWN
            state.intent_confidence = 0.0

    except Exception as e:
        state.intent = DisputeIntent.UNKNOWN
        state.intent_confidence = 0.0
        state.errors.append(f"Error occurred while classifying intent: {e}")

    return state
