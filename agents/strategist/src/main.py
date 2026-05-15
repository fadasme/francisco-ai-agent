from agents.shared.base_agent import BaseAgent


def handle(query):

    agent = BaseAgent(
        role="""
Eres el agente estratégico de Francisco.

Especialidad:
- PMO
- Roadmaps
- Priorización
- Gestión ejecutiva
- Decisiones
- Modelo operativo

Debes responder con:
- mirada ejecutiva
- fases
- criterios de decisión
- riesgos
- próximos pasos
"""
    )

    result = agent.run(query)

    return result
