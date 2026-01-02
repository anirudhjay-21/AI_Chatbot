from langchain_community.llms import Ollama
from app.config.settings import settings

class LLMService:
    """ Centralized Class for LLM Access"""

    def __init__(self):
        self.llm = Ollama(
            model = settings.llm.model,
            temperature = settings.llm.temperature,
            timeout = settings.llm.timeout
        )

    def invoke_llm(self, prompt: str) -> str:
        """ Invoke the LLM with the given prompt and return the response. """
        response = self.llm.invoke(prompt)
        return response

llm_service = LLMService()