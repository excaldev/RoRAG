
from pathlib import Path

from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
)

from core.config import DOCUMENTS_DIR


def load_documents() -> list[Document]:
    documents = []

    for file_path in DOCUMENTS_DIR.rglob("*"):
        if not file_path.is_file():
            continue

        suffix = file_path.suffix.lower()

        if suffix in {".txt", ".md"}:
            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )

        elif suffix == ".pdf":
            loader = PyPDFLoader(str(file_path))

        else:
            continue

        loaded = loader.load()

        for document in loaded:
            document.metadata["source"] = str(
                file_path.relative_to(DOCUMENTS_DIR)
            )

        documents.extend(loaded)

    return documents