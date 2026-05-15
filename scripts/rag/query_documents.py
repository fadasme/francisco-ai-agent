from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

DB_PATH = "memory/vectorstore/chroma"
EMBED_MODEL = "nomic-embed-text"

embeddings = OllamaEmbeddings(model=EMBED_MODEL)

vectorstore = Chroma(
    persist_directory=DB_PATH,
    embedding_function=embeddings
)

query = input("Pregunta: ")

results = vectorstore.similarity_search(query, k=3)

print("\nResultados encontrados:\n")

for i, doc in enumerate(results, start=1):
    print(f"--- Resultado {i} ---")
    print(f"Fuente: {doc.metadata.get('source')}")
    print(doc.page_content)
    print()
