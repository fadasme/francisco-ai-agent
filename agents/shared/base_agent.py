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

        if "pmo" in lower:
            return f"""
{query}

Priorizar documentos relacionados con:
PMO, Value Management Office, roadmap, gobierno, proyectos activos.
"""

        if "servicio" in lower or "servicios" in lower or "nexera" in lower:
            return f"""
{query}

Priorizar documentos relacionados con:
Servicios Nexera, PMO, QA, DevOps, automatización, IA, Release Management.
"""

        return query


    def run(self, query):

        rag_query = self.build_rag_query(
            query
        )

        rag = search_context(
            rag_query
        )

        prompt = f"""
Eres Nexera, un sistema de agentes IA orientado a consultoría tecnológica, PMO, QA, DevOps, automatización e IA aplicada.

ROL DEL AGENTE:

{self.role}

CONTEXTO RECUPERADO:

{rag["context"]}

PREGUNTA DEL USUARIO:

{query}

REGLAS OBLIGATORIAS:

- Usa el contexto recuperado como base de conocimiento.
- No copies texto literal de los documentos.
- No repitas listas exactamente iguales a las del contexto.
- Reinterpreta, resume y reorganiza la información.
- Responde como consultor senior.
- Mantén tono ejecutivo, técnico y entendible.
- Prioriza implementación real, quick wins, riesgos y próximos pasos.
- Si falta información, dilo explícitamente.
- No inventes experiencia, clientes ni herramientas que no estén en la base.
- Evita respuestas académicas o genéricas.
- Evita parecer un buscador documental.
- Responde en español.

FORMATO SUGERIDO:

# Respuesta
Explicación clara y ejecutiva.

# Puntos clave
Lista breve con los elementos más relevantes.

# Recomendación
Qué haría Nexera o cómo lo abordaría.

Genera una respuesta propia:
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

