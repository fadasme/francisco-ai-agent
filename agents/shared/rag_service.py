from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

DB_PATH = "memory/vectorstore/chroma"

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vectorstore = Chroma(
    persist_directory=DB_PATH,
    embedding_function=embeddings
)


def search_context(query, k=2):

    results = vectorstore.similarity_search_with_score(
        query,
        k=k
    )

    docs = []

    for doc, score in results:

        if score < 1.2:
            docs.append(doc)

    context = []
    sources = []

    for doc in docs:

        context.append(
            doc.page_content
        )

        source = doc.metadata.get(
            "source",
            "desconocido"
        )

        sources.append(source)

    return {
        "context": "\n\n".join(context),
        "sources": list(set(sources))
    }

