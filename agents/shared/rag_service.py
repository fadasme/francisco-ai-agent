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


def boost_by_topic(
    docs,
    query
):

    lower = query.lower()

    boosted = []

    for doc in docs:

        score = 0

        source = doc.metadata.get(
            "source",
            ""
        )


        # Servicios específicos
        if "qa" in lower:

            if "services/qa.md" in source:
                score += 800

            if "qa_experience.md" in source:
                score += 300


        if "devops" in lower:

            if "services/devops.md" in source:
                score += 800

            if "devops_experience.md" in source:
                score += 300


        if "pmo" in lower:

            if "services/pmo.md" in source:
                score += 800

            if "pmo_methodology.md" in source:
                score += 300


        if "release" in lower:

            if "services/release_management.md" in source:
                score += 800


        if (
            "ia" in lower
            or
            "agente" in lower
            or
            "agentes" in lower
        ):

            if "services/ai_agents.md" in source:
                score += 800


        # Catálogo general
        if any(
            x in lower
            for x in [
                "servicio",
                "servicios",
                "nexera"
            ]
        ):

            if "services.md" in source:
                score += 500


        # Herramientas
        if any(
            x in lower
            for x in [
                "herramienta",
                "herramientas",
                "stack",
                "ci/cd",
                "jenkins",
                "sonarqube",
                "azure devops"
            ]
        ):

            if "services/devops.md" in source:
                score += 500

            if "devops_experience.md" in source:
                score += 300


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



def search_context(
    query,
    k=12
):

    docs = vectorstore.similarity_search(
        query,
        k=k
    )


    docs = boost_by_topic(
        docs,
        query
    )


    docs = docs[:6]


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
        "sources": list(
            dict.fromkeys(
                sources
            )
        )
    }

