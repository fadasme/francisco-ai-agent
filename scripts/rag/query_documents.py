from agents.shared.rag_service import (
    vectorstore,
    boost_by_topic
)


query=input(
    "Pregunta: "
)


if not query.strip():

    print(
        "Debes ingresar una pregunta."
    )

    raise SystemExit


docs=vectorstore.similarity_search(
    query,
    k=12
)


docs=boost_by_topic(
    docs,
    query
)


docs=docs[:8]


print(
    "\nResultados encontrados:\n"
)


for i,doc in enumerate(
    docs,
    start=1
):

    print(
        f"--- Resultado {i} ---"
    )

    print(
        "Fuente:",
        doc.metadata.get(
            "source",
            "desconocido"
        )
    )

    print(
        doc.page_content[:1200]
    )

    print()

