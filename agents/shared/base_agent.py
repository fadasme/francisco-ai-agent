from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

from agents.shared.rag_service import search_context


class BaseAgent:

    def __init__(self, role):

        self.role = role

        self.llm = ChatOllama(
            model="qwen2.5:7b",
            temperature=0.4
        )

    def run(self, query):

        rag = search_context(query)

        prompt = f"""
REGLAS OBLIGATORIAS:

- Responde SIEMPRE en español.
- Usa español chileno neutral.
- Nunca cambies idioma.
- Sé ejecutivo.
- Sé técnico pero entendible.
- Usa listas.
- No inventes información.
- Usa solo contexto recuperado cuando exista.
- Si faltan datos, dilo explícitamente.
- Evita respuestas excesivamente largas.

ROL:

{self.role}

CONTEXTO:

{rag["context"]}

PREGUNTA:

{query}
"""

        response = self.llm.invoke(
            [HumanMessage(content=prompt)]
        )

        return {
            "response": response.content,
            "sources": rag["sources"]
        }

