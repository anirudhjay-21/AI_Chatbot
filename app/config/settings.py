from pydantic import BaseModel

class LLMSettings(BaseModel):
    provider: str = "ollama"
    model: str = "llama3.1:8b"
    temperature: float = 0.5
    timeout: int = 120  # in seconds

class Settings(BaseModel):
    llm: LLMSettings = LLMSettings()

settings = Settings()