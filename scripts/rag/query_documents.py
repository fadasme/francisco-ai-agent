from agents.shared.rag_service import search_context


query=input(
    "Pregunta: "
)


result=search_context(
    query,
    k=8
)


print(
    "\nResultados encontrados:\n"
)


contexts=result[
    "context"
].split(
    "\n\n"
)


sources=result[
    "sources"
]


for i,source in enumerate(sources):

    print(
        f"--- Resultado {i+1} ---"
    )

    print(
        f"Fuente: {source}"
    )

    try:

        print(
            contexts[i][:1200]
        )

    except:

        print(
            "[sin contenido]"
        )

    print()

