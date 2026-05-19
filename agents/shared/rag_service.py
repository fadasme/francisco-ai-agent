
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


def is_upload_query(query):
    lower = query.lower()

    triggers = [
        "documento",
        "documento cargado",
        "documento subido",
        "ultimo documento",
        "último documento",
        "resume documento",
        "resume el documento",
        "resumir documento",
        "que contiene el documento",
        "qué contiene el documento",
        "analiza documento",
        "analizar documento",
        "rag-es",
        "e54caa22",
        "uploads"
    ]

    return any(
        t in lower
        for t in triggers
    )


def allowed_sources(query):
    lower = query.lower()

    if is_upload_query(query):
        return [
            "data/private/knowledge/uploads/",
            "knowledge/uploads/"
        ]

    if "devops" in lower:
        return [
            "cases/banco_pichincha.md",
            "cases/onnetfibra.md",
            "cases/workmate.md",
            "devops_experience.md",
            "services/devops.md"
        ]

    if "qa" in lower:
        return [
            "services/qa.md",
            "qa_experience.md",
            "cases/onnetfibra.md"
        ]

    if "pmo" in lower:
        return [
            "services/pmo.md",
            "pmo_methodology.md"
        ]

    if "release" in lower:
        return [
            "services/release_management.md",
            "devops_experience.md",
            "cases/onnetfibra.md"
        ]

    if any(
        x in lower
        for x in [
            "ia",
            "ai",
            "agente",
            "agentes",
            "ollama",
            "openclaw",
            "llm",
            "rag"
        ]
    ):
        return [
            "services/ai_agents.md",
            "data/private/knowledge/uploads/",
            "knowledge/uploads/"
        ]

    return []


def boost_by_topic(docs, query):
    lower = query.lower()

    upload_query = is_upload_query(query)

    asking_experience = any(
        x in lower
        for x in [
            "experiencia",
            "casos",
            "clientes",
            "proyectos"
        ]
    )

    allowed = allowed_sources(query)

    boosted = []

    for doc in docs:
        source = doc.metadata.get(
            "source",
            ""
        )

        if allowed:
            if not any(
                x in source
                for x in allowed
            ):
                continue

        score = 0

        if upload_query:
            if "uploads/" in source:
                score += 5000
            if "services/" in source:
                score -= 2000
            if "cases/" in source:
                score -= 2000

        if asking_experience:
            if "cases/" in source:
                score += 1500
            if "_experience.md" in source:
                score += 1000
            if "services/" in source:
                score += 200

        if any(
            x in lower
            for x in [
                "servicio",
                "servicios",
                "ofrece",
                "implementa"
            ]
        ):
            if "services/" in source:
                score += 1500

        if "workmate" in source:
            score += 500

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


def search_context(query, k=50):
    docs = vectorstore.similarity_search(
        query,
        k=k
    )

    docs = boost_by_topic(
        docs,
        query
    )

    unique = []
    seen = set()

    for doc in docs:
        source = doc.metadata.get(
            "source",
            ""
        )

        if source not in seen:
            unique.append(doc)
            seen.add(source)

    docs = unique[:8]

    context = []
    sources = []

    for doc in docs:
        context.append(doc.page_content)
        sources.append(
            doc.metadata.get(
                "source",
                "desconocido"
            )
        )

    return {
        "context": "\n\n".join(context),
        "sources": sources
    }


def search(query, k=8):
    result = search_context(
        query,
        k=50
    )

    return {
        "content": result.get(
            "context",
            ""
        ),
        "sources": result.get(
            "sources",
            []
        )[:k]
    }


if __name__ == "__main__":
    query = input(
        "Pregunta: "
    )

    result = search_context(query)

    print("\nResultados encontrados:\n")

    for source in result["sources"]:
        print("-", source)

    print("\nContexto:\n")
    print(result["context"][:3000])
