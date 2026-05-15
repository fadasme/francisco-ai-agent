from pathlib import Path

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

DATA_PATH = Path("data/private")
DB_PATH = "memory/vectorstore/chroma"
EMBED_MODEL = "nomic-embed-text"


def load_markdown_documents():
    documents = []

    for file_path in DATA_PATH.rglob("*.md"):
        text = file_path.read_text(encoding="utf-8")
        documents.append(
            Document(
                page_content=text,
                metadata={"source": str(file_path)}
            )
        )

    return documents


def main():
    print("Cargando documentos...")
    documents = load_markdown_documents()

    print(f"Documentos encontrados: {len(documents)}")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)

    print(f"Chunks generados: {len(chunks)}")

    embeddings = OllamaEmbeddings(model=EMBED_MODEL)

    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_PATH
    )

    print("Base vectorial creada correctamente.")
    print(f"Ruta: {DB_PATH}")


if __name__ == "__main__":
    main()
