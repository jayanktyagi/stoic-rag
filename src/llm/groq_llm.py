import os
from groq import Groq
from src.llm.base import BaseLLM
from config.config import settings

class GroqLLM(BaseLLM):
    def __init__(
        self,
        model: str = "llama-3.1-8b-instant",
        temperature: float = 0.2
    ):
        self.client = Groq(api_key=settings.GROQ_API_KEY)
        self.model = model
        self.temperature = temperature

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=self.temperature
        )
        return response.choices[0].message.content.strip()
