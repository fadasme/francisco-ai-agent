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


        if "pmo" in lower:

            if "pmo_methodology.md" in source:

                score += 200


        if "qa" in lower:

            if "qa_experience.md" in source:

                score += 200


        if "devops" in lower:

            if "devops_experience.md" in source:

                score += 200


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
    k=8
):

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
        "sources": list(
            dict.fromkeys(
                sources
            )
        )
    }

