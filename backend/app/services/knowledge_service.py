from typing import List, Dict, Any
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.knowledge import KnowledgeDocument, KnowledgeChunk
from app.services.embedding_service import embedding_service


class KnowledgeService:
    @staticmethod
    def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100) -> List[str]:
        words = text.split()
        if len(words) <= chunk_size:
            return [text]

        chunks = []
        start = 0
        while start < len(words):
            end = start + chunk_size
            chunk = " ".join(words[start:end])
            chunks.append(chunk)
            start += chunk_size - overlap
        return chunks

    async def ingest_knowledge_document(
        self,
        db: AsyncSession,
        title: str,
        category: str,
        file_path: str,
        file_type: str,
        sections_content: List[Dict[str, Any]],
    ) -> KnowledgeDocument:
        doc = KnowledgeDocument(
            title=title,
            category=category,
            file_path=file_path,
            file_type=file_type,
            metadata_info={"total_sections": len(sections_content)},
        )
        db.add(doc)
        await db.flush()  # assign doc.id

        chunk_counter = 0
        for section in sections_content:
            page_no = section.get("page_number")
            raw_text = section.get("content", "")
            chunks = self.chunk_text(raw_text, chunk_size=350, overlap=50)

            for chunk_str in chunks:
                if not chunk_str.strip():
                    continue
                embedding = await embedding_service.get_embedding(chunk_str)
                chunk_record = KnowledgeChunk(
                    document_id=doc.id,
                    chunk_index=chunk_counter,
                    content=chunk_str,
                    page_number=page_no,
                    embedding=embedding,
                    metadata_info={"section_title": section.get("title", "")},
                )
                db.add(chunk_record)
                chunk_counter += 1

        await db.commit()
        await db.refresh(doc)
        return doc

    async def search_relevant_chunks(
        self,
        db: AsyncSession,
        query: str,
        category_filter: str | None = None,
        top_k: int = 5,
    ) -> List[Dict[str, Any]]:
        query_embedding = await embedding_service.get_embedding(query)

        # L2 / Cosine distance search using pgvector
        stmt = select(
            KnowledgeChunk,
            KnowledgeDocument.title.label("doc_title"),
            KnowledgeDocument.category.label("doc_category"),
            KnowledgeChunk.embedding.cosine_distance(query_embedding).label("distance"),
        ).join(KnowledgeDocument, KnowledgeChunk.document_id == KnowledgeDocument.id)

        if category_filter:
            stmt = stmt.where(KnowledgeDocument.category == category_filter)

        stmt = stmt.order_by("distance").limit(top_k)
        result = await db.execute(stmt)
        rows = result.all()

        results = []
        for chunk, doc_title, doc_category, distance in rows:
            results.append(
                {
                    "chunk_id": chunk.id,
                    "document_id": chunk.document_id,
                    "doc_title": doc_title,
                    "category": doc_category,
                    "content": chunk.content,
                    "page_number": chunk.page_number,
                    "score": float(1 - distance),  # Cosine similarity score
                    "section_title": chunk.metadata_info.get("section_title", ""),
                }
            )
        return results


knowledge_service = KnowledgeService()