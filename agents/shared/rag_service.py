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


def search_context(query, k=3):

    docs = vectorstore.similarity_search(
        query,
        k=k
    )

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
        "context":"\n\n".join(context),
        "sources":list(set(sources))
    }
