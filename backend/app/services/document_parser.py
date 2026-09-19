import os
from typing import List, Dict, Any
from pypdf import PdfReader
from docx import Document as DocxDocument


class ParsedSection:
    def __init__(self, title: str, content: str, page_number: int | None = None):
        self.title = title
        self.content = content
        self.page_number = page_number

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "content": self.content,
            "page_number": self.page_number,
        }


class DocumentParser:
    @staticmethod
    def parse_pdf(file_path: str) -> List[ParsedSection]:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        reader = PdfReader(file_path)
        sections: List[ParsedSection] = []

        for idx, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            text = text.strip()
            if text:
                sections.append(
                    ParsedSection(
                        title=f"Page {idx + 1}",
                        content=text,
                        page_number=idx + 1,
                    )
                )

        return sections

    @staticmethod
    def parse_docx(file_path: str) -> List[ParsedSection]:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        doc = DocxDocument(file_path)
        sections: List[ParsedSection] = []
        current_title = "Introduction"
        current_paragraphs: List[str] = []
        section_idx = 1

        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                continue

            # Heading styles indicate section boundaries
            if para.style and para.style.name and para.style.name.startswith("Heading"):
                if current_paragraphs:
                    sections.append(
                        ParsedSection(
                            title=current_title,
                            content="\n".join(current_paragraphs),
                            page_number=section_idx,
                        )
                    )
                    section_idx += 1
                    current_paragraphs = []
                current_title = text
            else:
                current_paragraphs.append(text)

        if current_paragraphs:
            sections.append(
                ParsedSection(
                    title=current_title,
                    content="\n".join(current_paragraphs),
                    page_number=section_idx,
                )
            )

        return sections

    @classmethod
    def parse_file(cls, file_path: str, file_type: str) -> List[ParsedSection]:
        cleaned_type = file_type.lower().replace(".", "")
        if cleaned_type == "pdf":
            return cls.parse_pdf(file_path)
        elif cleaned_type in ["docx", "doc"]:
            return cls.parse_docx(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_type}")