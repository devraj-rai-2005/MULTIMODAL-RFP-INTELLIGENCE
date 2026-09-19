from typing import Type, TypeVar
from pydantic import BaseModel
from google import genai
from google.genai import types
from app.core.config import settings

T = TypeVar("T", bound=BaseModel)


class BaseAgent:
    def __init__(self, name: str, system_prompt: str, model: str | None = None):
        self.name = name
        self.system_prompt = system_prompt
        self.model = model or settings.GEMINI_MODEL
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)

    async def generate_structured(
        self,
        prompt: str,
        response_schema: Type[T],
    ) -> T:
        config = types.GenerateContentConfig(
            system_instruction=self.system_prompt,
            response_mime_type="application/json",
            response_schema=response_schema,
            temperature=0.1,
        )
        response = await self.client.aio.models.generate_content(
            model=self.model,
            contents=prompt,
            config=config,
        )
        return response_schema.model_validate_json(response.text)