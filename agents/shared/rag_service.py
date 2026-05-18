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


def boost_by_topic(docs, query):

    lower = query.lower()

    boosted = []

    for doc in docs:

        source = doc.metadata.get("source", "")

        score = 0

        if "devops" in lower:
            if "devops_experience.md" in source:
                score += 100

        if "qa" in lower:
            if "qa_experience.md" in source:
                score += 100

        if "pmo" in lower or "clinica" in lower or "clínica" in lower:
            if "pmo_methodology.md" in source:
                score += 100

        boosted.append(
            (
                score,
                doc
            )
        )

    boosted.sort(
        key=lambda x: x[0],
        reverse=True
    )

    return [
        doc
        for score, doc in boosted
    ]


def search_context(query, k=8):

    docs = vectorstore.similarity_search(
        query,
        k=k
    )

    docs = boost_by_topic(
        docs,
        query
    )

    docs = docs[:5]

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

        sources.append(
            source
        )

    return {
        "context": "\n\n".join(context),
        "sources": list(dict.fromkeys(sources))
    }
