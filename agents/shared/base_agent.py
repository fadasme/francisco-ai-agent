from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

from agents.shared.rag_service import search_context


class BaseAgent:

    def __init__(
        self,
        role
    ):

        self.role = role

        self.llm = ChatOllama(
            model="qwen2.5:7b",
            temperature=0.3
        )


    def build_rag_query(
        self,
        query
    ):

        lower = query.lower()


        if "qa" in lower:

            return f"""
{query}

Priorizar documentos relacionados con:
QA, calidad de software, testing, automatización QA, integración QA DevOps, entregables QA, recursos QA.
"""


        if "devops" in lower:

            return f"""
{query}

Priorizar documentos relacionados con:
DevOps, CI/CD, Jenkins, Sonarqube, Azure DevOps, DORA Metrics, casos DevOps, Banco Pichincha, OnnetFibra, Workmate.
"""


        if "pmo" in lower:

            return f"""
{query}

Priorizar documentos relacionados con:
PMO, Value Management Office, roadmap, gobierno, proyectos activos, KPIs.
"""


        if (
            "servicio" in lower
            or
            "servicios" in lower
            or
            "nexera" in lower
        ):

            return f"""
{query}

Priorizar documentos relacionados con:
Servicios Nexera, PMO, QA, DevOps, automatización, IA, Release Management.
"""


        return query



    def run(
        self,
        query
    ):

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

CONSULTA DEL USUARIO:

{query}

REGLAS GLOBALES OBLIGATORIAS:

- Usa el contexto recuperado como base de conocimiento.
- Usa SOLO información disponible en el contexto.
- No inventes clientes.
- No inventes proyectos.
- No inventes resultados.
- No inventes herramientas.
- No inventes metodologías.
- Si el contexto no tiene información suficiente, responde:
  "No tengo información suficiente documentada en la base Nexera."
- No copies texto literal de los documentos.
- Reinterpreta, resume y organiza la información.
- Responde como consultor senior.
- Mantén tono ejecutivo, técnico y entendible.
- Prioriza implementación real, quick wins, riesgos y próximos pasos.
- Evita respuestas académicas o genéricas.
- Evita parecer un buscador documental.
- Responde siempre en español.

REGLA CRÍTICA DE FORMATO:

- No impongas secciones fijas desde este archivo.
- No fuerces siempre:
  # Respuesta
  # Puntos clave
  # Recomendación
- Usa el formato solicitado por el ROL DEL AGENTE.
- Si el rol define formato para experiencia, usa ese formato.
- Si el rol define formato para implementación, usa ese formato.
- Si el rol define formato para servicios, usa ese formato.
- Si el rol no define formato específico, usa una estructura ejecutiva breve y natural.

INSTRUCCIÓN FINAL:

Genera una respuesta propia, basada en el contexto y respetando el formato del rol.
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

