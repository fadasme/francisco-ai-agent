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

    def build_rag_query(self, query):

        lower = query.lower()

        if "qa" in lower or "devops" in lower:
            return f"""
{query}

Priorizar documentos relacionados con:
QA, calidad de software, automatización, DevOps, CI/CD, Release Management, DORA Metrics.
"""

        if "pmo" in lower or "clínica" in lower or "clinica" in lower:
            return f"""
{query}

Priorizar documentos relacionados con:
PMO clínica, oficina de proyectos clínica, Value Management Office, roadmap, gobierno, proyectos activos.
"""

        return query

    def run(self, query):

        rag_query = self.build_rag_query(query)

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
- Si el contexto no contiene la respuesta, dilo explícitamente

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

