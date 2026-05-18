from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

DB_PATH="memory/vectorstore/chroma"

embeddings=OllamaEmbeddings(
    model="nomic-embed-text"
)

vectorstore=Chroma(
    persist_directory=DB_PATH,
    embedding_function=embeddings
)

query=input(
    "Pregunta: "
)

results=vectorstore.similarity_search(
    query,
    k=8
)

print(
    "\nResultados encontrados:"
)

for i,doc in enumerate(
    results
):

    print(
        f"\n--- Resultado {i+1} ---"
    )

    print(
        "Fuente:",
        doc.metadata.get(
            "source"
        )
    )

    print(
        doc.page_content
    )

