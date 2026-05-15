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

        rag_query = f"""
{query}

Priorizar documentos relacionados al topic de la sesión.

Si el topic es PMO clínica, priorizar:
- PMO clínica
- oficina de proyectos clínica
- Value Management Office
- roadmap
- gobierno
- proyectos activos
"""

        rag = search_context(
            rag_query
        )

        prompt = f"""
REGLAS OBLIGATORIAS:

- Responde SIEMPRE en español
- Usa español chileno neutral
- No inventes información
- Sé ejecutivo
- Usa listas
- Usa el contexto recuperado como fuente principal

ROL:

{self.role}

CONTEXTO:

{rag["context"]}

PREGUNTA:

{query}
"""

        response = self.llm.invoke(
            [
                HumanMessage(
                    content=prompt
                )
            ]
        )

        return {
            "response": response.content,
            "sources": rag["sources"]
        }

