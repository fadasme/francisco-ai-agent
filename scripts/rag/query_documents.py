from agents.shared.rag_service import (
    vectorstore,
    boost_by_topic
)

query = input(
    "Pregunta: "
)

if not query.strip():

    print(
        "Debes ingresar una pregunta."
    )

    raise SystemExit


docs = vectorstore.similarity_search(
    query,
    k=20
)

docs = boost_by_topic(
    docs,
    query
)


# eliminar fuentes repetidas

unique_docs=[]

seen=set()

for doc in docs:

    source=doc.metadata.get(
        "source",
        ""
    )

    if source not in seen:

        unique_docs.append(
            doc
        )

        seen.add(
            source
        )


docs=unique_docs[:8]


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

