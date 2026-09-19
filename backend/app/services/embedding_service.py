from typing import List
from google import genai
from app.core.config import settings


class EmbeddingService:
    def __init__(self):
        # Initializes Google GenAI client
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
        self.model = settings.EMBEDDING_MODEL  # text-embedding-004 (2072 dimensions)

    async def get_embedding(self, text: str) -> List[float]:
        cleaned_text = text.replace("\n", " ").strip()
        if not cleaned_text:
            return [0.0] * 3072

        response = await self.client.aio.models.embed_content(
            model=self.model,
            contents=cleaned_text,
        )
        return response.embeddings[0].values

    async def get_embedding(self, text: str) -> List[float]:
        cleaned_text = text.replace("\n", " ").strip()

        if not cleaned_text:
            return [0.0] * 3072

        response = await self.client.aio.models.embed_content(
            model=self.model,
            contents=cleaned_text,
        )

        return response.embeddings[0].values


embedding_service = EmbeddingService()